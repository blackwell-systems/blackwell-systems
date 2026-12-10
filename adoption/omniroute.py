"""Measures how far GCF's vendored encoder has travelled inside OmniRoute.

OmniRoute (cheaper-inference/OmniRoute) vendors GCF's TypeScript encoder into its compression
engine. Every fork made after that commit carries the encoder, and so does every standalone copy
of the repository. This script counts both, verifies a sample of each against the repositories
themselves, and writes the results to:

    adoption/omniroute.json      the raw numbers
    docs/omniroute-copies.csv    the standalone copies, with stars
    docs/OMNIROUTE.md            the write-up

Usage: python3 adoption/omniroute.py   (needs an authenticated gh CLI; about ten minutes, because
GitHub code search allows about ten requests a minute)

Limits: GitHub's code search is capped at 1,000 results and skips repositories it has not indexed,
so the standalone count is a floor. A fork count is what exists today: deleted forks are gone.
"""
import collections, csv, datetime, json, os, subprocess, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ORIGIN = 'cheaper-inference/OmniRoute'
PATH = 'open-sse/services/compression/engines/headroom/gcf'
SAMPLE = 30


def gh(args):
    r = subprocess.run(['gh'] + args, capture_output=True, text=True)
    return r.stdout, r.returncode


def api(endpoint, **params):
    args = ['api', '-X', 'GET', endpoint]
    for k, v in params.items():
        args += ['-f', f'{k}={v}']
    return args


def vendoring_date():
    out, _ = gh(api(f'repos/{ORIGIN}/commits', path=PATH, per_page=100) + ['--paginate', '--jq', '.[].commit.author.date'])
    dates = sorted(l for l in out.split() if l)
    return dates[0]


def count_forks(cutoff):
    after, page, by_month, names = 0, 1, collections.Counter(), []
    while True:
        out, rc = gh(api(f'repos/{ORIGIN}/forks', sort='newest', per_page=100, page=page) + ['--jq', '[.[]|{n:.full_name,c:.created_at}]'])
        if rc != 0:
            raise SystemExit(f'forks page {page} failed')
        rows = json.loads(out)
        if not rows:
            break
        old = False
        for row in rows:
            t = datetime.datetime.fromisoformat(row['c'].replace('Z', '+00:00'))
            if t >= cutoff:
                after += 1
                by_month[t.strftime('%Y-%m')] += 1
                names.append(row['n'])
            else:
                old = True
        if old:
            break
        page += 1
    return after, by_month, names


def has_path(repo):
    out, rc = gh(['api', f'repos/{repo}/contents/{PATH}', '--jq', '[.[].name]|join(",")'])
    return rc == 0 and bool(out.strip())


def find_copies():
    hits = collections.defaultdict(set)
    queries = [f'path:{PATH}', '"headroom/gcf" filename:index.ts path:open-sse', f'filename:generic.ts path:{PATH}']
    for q in queries:
        for page in range(1, 11):
            out, _ = gh(api('search/code', q=q, per_page=100, page=page) + ['--jq', '.items[]|"\\(.repository.full_name)\\t\\(.path)"'])
            time.sleep(7)
            lines = [l for l in out.split('\n') if l]
            for l in lines:
                repo, path = l.split('\t')
                hits[repo].add(path)
            if len(lines) < 100:
                break
    repos = sorted(hits)
    meta = {}
    for i in range(0, len(repos), 40):
        chunk = repos[i:i + 40]
        q = 'query{' + ' '.join(
            f'r{j}: repository(owner:{json.dumps(r.split("/")[0])}, name:{json.dumps(r.split("/")[1])}){{nameWithOwner isFork isArchived stargazerCount}}'
            for j, r in enumerate(chunk)) + '}'
        out, _ = gh(['api', 'graphql', '-f', 'query=' + q])
        try:
            data = json.loads(out)['data']
        except Exception:
            data = {}
        for j, r in enumerate(chunk):
            meta[r] = data.get(f'r{j}')
    return repos, meta


def main():
    today = datetime.date.today().isoformat()
    vend = vendoring_date()
    cutoff = datetime.datetime.fromisoformat(vend.replace('Z', '+00:00'))
    out, _ = gh(['api', f'repos/{ORIGIN}', '--jq', '{stars:.stargazers_count,forks:.forks_count}'])
    origin = json.loads(out)
    print('vendored', vend, origin, flush=True)

    since, by_month, names = count_forks(cutoff)
    print('forks since vendoring', since, flush=True)
    step = max(1, len(names) // SAMPLE)
    sample = names[::step][:SAMPLE]
    carried = [f for f in sample if has_path(f)]
    print('sample', len(carried), 'of', len(sample), flush=True)

    repos, meta = find_copies()
    rows = []
    for r in repos:
        m = meta.get(r)
        if not m or m['isFork'] or r.lower() == ORIGIN.lower():
            continue
        if not has_path(r):
            continue
        rows.append({'repo': r, 'stars': m['stargazerCount'], 'archived': m['isArchived']})
    rows.sort(key=lambda x: (-x['stars'], x['repo'].lower()))
    print('standalone copies', len(rows), flush=True)

    data = {
        'measured': today, 'origin': ORIGIN, 'path': PATH, 'vendored_on': vend,
        'origin_stars': origin['stars'], 'origin_forks_total': origin['forks'],
        'forks_since_vendoring': since, 'forks_by_month': dict(sorted(by_month.items())),
        'fork_sample_size': len(sample), 'fork_sample_carrying': len(carried),
        'standalone_copies': len(rows), 'standalone_copy_stars': sum(r['stars'] for r in rows),
    }
    json.dump(data, open(os.path.join(HERE, 'omniroute.json'), 'w'), indent=2)
    with open(os.path.join(ROOT, 'docs', 'omniroute-copies.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['repo', 'stars', 'archived'])
        w.writeheader()
        w.writerows(rows)
    render(data, rows)


def render(d, rows):
    months = '\n'.join(f'| {m} | {n:,} |' for m, n in d['forks_by_month'].items())
    md = f'''# GCF inside OmniRoute

[OmniRoute](https://github.com/{d['origin']}) ({d['origin_stars']:,} stars) vendors GCF's TypeScript encoder into its compression engine, in `{d['path']}/`. The file header says so: "Vendored from gcf-typescript for zero-dependency integration", with a link to [gcf-typescript](https://github.com/blackwell-systems/gcf-typescript).

I wrote this integration. OmniRoute wanted a zero-dependency compression engine, so I vendored the encoder and wired it in myself: [pull request #4167](https://github.com/cheaper-inference/OmniRoute/pull/4167) (merged 2026-06-18, 1,914 lines across 10 files), after the discussion in [issue #3876](https://github.com/cheaper-inference/OmniRoute/issues/3876). Two follow-ups updated it as the format moved: [#6838](https://github.com/cheaper-inference/OmniRoute/pull/6838) (spec v3.2, nested flattening) and [#10807](https://github.com/cheaper-inference/OmniRoute/pull/10807) (numeric-domain and surplus fixes). All three are merged. The change reached OmniRoute's default branch on 2026-06-19, in release v3.8.29, which is the date forks are counted from.

Because the encoder lives in the repository itself, anything built from that repository carries it. That is a different kind of adoption from a dependency one project chooses to add: every fork inherits GCF on the day it is created.

## How OmniRoute uses it

OmniRoute does not just ship the files. Its Headroom compression engine has a stage, SmartCrusher, that finds JSON arrays of objects in a request (at least 8 rows by default) and replaces them with a GCF block whenever the GCF form is strictly smaller than the JSON. The engine's `enabled` setting defaults to true. A fork inherits that code path along with the encoder.

## The numbers (measured {d['measured']})

| | Count |
|---|---|
| OmniRoute stars | {d['origin_stars']:,} |
| Forks of OmniRoute, all time | {d['origin_forks_total']:,} |
| **Forks created since the encoder was vendored in ({d['vendored_on'][:10]})** | **{d['forks_since_vendoring']:,}** |
| **Standalone copies of OmniRoute that carry the encoder** | **{d['standalone_copies']:,}** |

Forks created since the encoder was vendored in, by month:

| Month | Forks |
|---|---|
{months}

## How this was checked

- **Vendoring date.** The earliest commit on OmniRoute's default branch that touches `{d['path']}/`.
- **Forks.** Every fork of OmniRoute, newest first, counted while its creation time is on or after that date. Forks made earlier do not carry the encoder and are not counted.
- **Forks carry it.** {d['fork_sample_carrying']} of {d['fork_sample_size']} forks, sampled evenly across the whole range, were opened and contain `{d['path']}/`.
- **Standalone copies.** Repositories that GitHub does not list as forks but contain that folder, found with code search and then opened one by one. OmniRoute itself is excluded. The copies are listed with their stars in [omniroute-copies.csv](omniroute-copies.csv); together they have {d['standalone_copy_stars']:,} stars, so they are individual copies and not a second ecosystem.

## Limits

- The fork count is what exists today. Deleted forks are gone from it, and forks of forks are not included, so it is a floor.
- GitHub code search is capped at 1,000 results and skips repositories it has not indexed, so the standalone count is a floor too.
- "Carries the encoder" means the files are in the repository. It does not say that every fork runs or enables the GCF compression path.

Re-run `python3 adoption/omniroute.py` to refresh every number on this page.
'''
    open(os.path.join(ROOT, 'docs', 'OMNIROUTE.md'), 'w').write(md)


if __name__ == '__main__':
    main()
