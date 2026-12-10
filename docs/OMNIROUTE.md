# GCF inside OmniRoute

[OmniRoute](https://github.com/cheaper-inference/OmniRoute) (93,239 stars) vendors GCF's TypeScript encoder into its compression engine, in `open-sse/services/compression/engines/headroom/gcf/`. The file header says so: "Vendored from gcf-typescript for zero-dependency integration", with a link to [gcf-typescript](https://github.com/blackwell-systems/gcf-typescript).

I wrote this integration. OmniRoute wanted a zero-dependency compression engine, so I vendored the encoder and wired it in myself: [pull request #4167](https://github.com/cheaper-inference/OmniRoute/pull/4167) (merged 2026-06-18, 1,914 lines across 10 files), after the discussion in [issue #3876](https://github.com/cheaper-inference/OmniRoute/issues/3876). Two follow-ups updated it as the format moved: [#6838](https://github.com/cheaper-inference/OmniRoute/pull/6838) (spec v3.2, nested flattening) and [#10807](https://github.com/cheaper-inference/OmniRoute/pull/10807) (numeric-domain and surplus fixes). All three are merged. The change reached OmniRoute's default branch on 2026-06-19, in release v3.8.29, which is the date forks are counted from.

Because the encoder lives in the repository itself, anything built from that repository carries it. That is a different kind of adoption from a dependency one project chooses to add: every fork inherits GCF on the day it is created.

## How OmniRoute uses it

OmniRoute does not just ship the files. Its Headroom compression engine has a stage, SmartCrusher, that finds JSON arrays of objects in a request (at least 8 rows by default) and replaces them with a GCF block whenever the GCF form is strictly smaller than the JSON. The engine's `enabled` setting defaults to true. A fork inherits that code path along with the encoder.

## The numbers (measured 2026-12-09)

| | Count |
|---|---|
| OmniRoute stars | 93,239 |
| Forks of OmniRoute, all time | 14,748 |
| **Forks created since the encoder was vendored in (2026-06-19)** | **13,798** |
| **Standalone copies of OmniRoute that carry the encoder** | **56** |

Forks created since the encoder was vendored in, by month:

| Month | Forks |
|---|---|
| 2026-06 | 241 |
| 2026-07 | 3,197 |
| 2026-08 | 3,595 |
| 2026-09 | 2,096 |
| 2026-10 | 2,294 |
| 2026-11 | 1,910 |
| 2026-12 | 465 |

## How this was checked

- **Vendoring date.** The earliest commit on OmniRoute's default branch that touches `open-sse/services/compression/engines/headroom/gcf/`.
- **Forks.** Every fork of OmniRoute, newest first, counted while its creation time is on or after that date. Forks made earlier do not carry the encoder and are not counted.
- **Forks carry it.** 30 of 30 forks, sampled evenly across the whole range, were opened and contain `open-sse/services/compression/engines/headroom/gcf/`.
- **Standalone copies.** Repositories that GitHub does not list as forks but contain that folder, found with code search and then opened one by one. OmniRoute itself is excluded. The copies are listed with their stars in [omniroute-copies.csv](omniroute-copies.csv); together they have 120 stars, so they are individual copies and not a second ecosystem.

## Limits

- The fork count is what exists today. Deleted forks are gone from it, and forks of forks are not included, so it is a floor.
- GitHub code search is capped at 1,000 results and skips repositories it has not indexed, so the standalone count is a floor too.
- "Carries the encoder" means the files are in the repository. It does not say that every fork runs or enables the GCF compression path.

Re-run `python3 adoption/omniroute.py` to refresh every number on this page.
