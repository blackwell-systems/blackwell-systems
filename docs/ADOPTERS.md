# Adopters

Third-party repositories that use Blackwell Systems projects, each verified by opening the file listed under Evidence. Last verified 2026-12-30.

**147 repositories across 84 organizations and developers**, plus 2 adopters without a public repository (Open Data Products SDK, SkyElite).

| Project | Repositories |
|---|---|
| [GCF](https://github.com/blackwell-systems/gcf) | 28 |
| [agent-lsp](https://github.com/blackwell-systems/agent-lsp) | 56 |
| [mcp-assert](https://github.com/blackwell-systems/mcp-assert) | 42 |
| [GCP emulators](https://github.com/blackwell-systems/gcp-emulator) | 20 |
| [claudewatch](https://github.com/blackwell-systems/claudewatch) | 2 |

Counted: direct use in code, dependency manifests, MCP and editor configs, CI, containers, packaging, and vendored skills. Not counted: our own repositories, forks, copies of an adopting project, packages that arrive only indirectly through another dependency (lockfile-only), catalogs and awesome lists, documentation-only mentions, and unrelated projects that share a name. The full method and scripts are in [`adoption/`](../adoption/).

## GCF

| Repository | Stars | How it is used | Evidence |
|---|---|---|---|
| [cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute) | 98,124 | GCF encoder vendored into its compression engine | `open-sse/services/compression/engines/headroom/gcf/index.ts` |
| [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 65,032 | Optional GCF output for MCP tool results | `package.json` |
| [CodeGraphContext/CodeGraphContext](https://github.com/CodeGraphContext/CodeGraphContext) | 4,514 | Optional GCF output (gcf-python) | `pyproject.toml` |
| [automateyournetwork/netclaw](https://github.com/automateyournetwork/netclaw) | 775 | GCF for MCP responses (gcf-python) | `src/netclaw_tokens/requirements.txt` |
| [Fast-Editor/Lynkr](https://github.com/Fast-Editor/Lynkr) | 648 | GCF context encoding | `package.json` |
| [stevesolun/ctx](https://github.com/stevesolun/ctx) | 595 | Optional GCF extra (gcf-python) | `pyproject.toml` |
| [erikdarlingdata/PerformanceMonitor](https://github.com/erikdarlingdata/PerformanceMonitor) | 549 | Opt-in GCF output for MCP tools (.NET SDK) | `Directory.Packages.props` |
| [cr7258/elasticsearch-mcp-server](https://github.com/cr7258/elasticsearch-mcp-server) | 328 | GCF responses (gcf-python) | `pyproject.toml` |
| [alokemajumder/Wazuh-MCP-Server](https://github.com/alokemajumder/Wazuh-MCP-Server) | 310 | Opt-in GCF responses (gcf-python) | `pyproject.toml` |
| [speakeasy-api/openapi](https://github.com/speakeasy-api/openapi) | 279 | GCF output in its oq CLI | `go.mod` |
| [daniel3303/Equibles](https://github.com/daniel3303/Equibles) | 261 | Opt-in GCF output for table tools (.NET SDK) | `Directory.Packages.props` |
| [erikdarlingdata/PerformanceStudio](https://github.com/erikdarlingdata/PerformanceStudio) | 257 | Opt-in GCF output for MCP tools (.NET SDK) | `Directory.Packages.props` |
| [alokemajumder/pfsense-mcp-server](https://github.com/alokemajumder/pfsense-mcp-server) | 134 | Opt-in GCF responses | `src/server.py` |
| [sieteunoseis/mcp-cisco-support](https://github.com/sieteunoseis/mcp-cisco-support) | 35 | GCF response format | `package.json` |
| [NETGVai/NeuroNest](https://github.com/NETGVai/NeuroNest) | 21 | GCF serializer | `package.json` |
| [operasoftware/opera-devtools-mcp](https://github.com/operasoftware/opera-devtools-mcp) | 17 | Optional GCF output for MCP tool results | `package.json` |
| [hewimetall/vmcp](https://github.com/hewimetall/vmcp) | 13 | GCF output from its MCP gateway | `crates/vmcp-server/src/gcf_out.rs` |
| [thawkins/ragent](https://github.com/thawkins/ragent) | 11 | GCF crate behind a config flag | `crates/ragent-config/src/gcf.rs` |
| [dmmdea/offload-harness](https://github.com/dmmdea/offload-harness) | 5 | GCF encoding in its harness | `internal/gcf/gcf.go` |
| [pcDamasceno/neterse](https://github.com/pcDamasceno/neterse) | 3 | Optional GCF extra (gcf-python) | `pyproject.toml` |
| [chaitanya-sharmaa/axon](https://github.com/chaitanya-sharmaa/axon) | 2 | GCF (gcf-python) | `pyproject.toml` |
| [payfacto/bb](https://github.com/payfacto/bb) | 1 | GCF output for agent consumption | `go.mod` |
| [attilaolah/nur-packages](https://github.com/attilaolah/nur-packages) | 0 | Nix User Repository package that builds gcf-proxy from source, kept current by nvfetcher | `pkgs/gcf-proxy/default.nix` |
| [ChetanKoneru/gcf-mode](https://github.com/ChetanKoneru/gcf-mode) | 0 | Emacs major mode for .gcf files | `gcf-mode.el` |
| [MarcoValdovinos/pcs-protocol](https://github.com/MarcoValdovinos/pcs-protocol) | 0 | Returns GCF instead of JSON from a dashboard API route (encodeGeneric) | `services/marv-integrity/apps/web-dashboard/package.json` |
| [Starlight-Digital/bram](https://github.com/Starlight-Digital/bram) | 0 | GCF output format (gcf-go) | `go.mod` |
| [Starlight-Digital/clyde](https://github.com/Starlight-Digital/clyde) | 0 | GCF agent context (gcf-go) | `go.mod` |
| [Starlight-Digital/loom](https://github.com/Starlight-Digital/loom) | 0 | GCF snapshots (gcf-go) | `go.mod` |

## agent-lsp

| Repository | Stars | How it is used | Evidence |
|---|---|---|---|
| [NVlabs/Skill2Env](https://github.com/NVlabs/Skill2Env) | 594 | Vendors agent-lsp skills | `lsp-safe-edit SKILL.md` |
| [nix-community/nur-combined](https://github.com/nix-community/nur-combined) | 211 | Packaged in the Nix User Repository | `NUR package` |
| [liuyanghejerry/Clausura](https://github.com/liuyanghejerry/Clausura) | 205 | agent-lsp as a command backend for CI code review | `examples/mcp-lsp-review.yaml` |
| [kevinelliott/agentmanager](https://github.com/kevinelliott/agentmanager) | 48 | Agent catalog entry with npm install, update and detection commands | `catalog.json` |
| [sudosubin/agents.nix](https://github.com/sudosubin/agents.nix) | 26 | agent-lsp skills packaged for Nix | `skills` |
| [swordtraveller/codey](https://github.com/swordtraveller/codey) | 22 | Desktop agent app with built-in agent-lsp integration and guidance | `src/main/mcp/tool-provider.ts` |
| [artemnoor/CodeSlicer](https://github.com/artemnoor/CodeSlicer) | 14 | CI tests against agent-lsp | `pyproject.toml` |
| [hewimetall/vmcp](https://github.com/hewimetall/vmcp) | 13 | agent-lsp as the LSP layer behind its gateway | `scripts/run-agent-lsp.sh` |
| [krabka-io/krabka-broker](https://github.com/krabka-io/krabka-broker) | 13 | agent-lsp in project MCP config | `.mcp.json` |
| [loic-roux-404/plateforme](https://github.com/loic-roux-404/plateforme) | 7 | agent-lsp in VS Code MCP config (Nix, Terraform, YAML) | `.vscode/mcp.json` |
| [AlexaDeWit/Ecluse](https://github.com/AlexaDeWit/Ecluse) | 6 | agent-lsp in project MCP config | `.mcp.json` |
| [islee23520/agy-omo-plugins](https://github.com/islee23520/agy-omo-plugins) | 5 | Multi-agent plugin suite for Google Antigravity that runs agent-lsp (v0.30.1) as its LSP engine through an MCP launcher, with an lsp-setup skill | `plugins/omo-native/scripts/lsp_mcp.py` |
| [OKHP3/skillz](https://github.com/OKHP3/skillz) | 5 | Vendors agent-lsp skills | `lsp-safe-edit SKILL.md` |
| [berlinguyinca/autospec](https://github.com/berlinguyinca/autospec) | 3 | agent-lsp code-intelligence backend | `docs/code-intelligence.md` |
| [Mission-Platform/composable-mission-ready-platform](https://github.com/Mission-Platform/composable-mission-ready-platform) | 2 | Vendors agent-lsp skills | `lsp-safe-edit SKILL.md` |
| [Hellblazer/qwen-coprocessor-stack](https://github.com/Hellblazer/qwen-coprocessor-stack) | 1 | agent-lsp MCP server for coprocessor agents | `config/coprocessor-pool-codeintel.example.json` |
| [krabka-io/gres](https://github.com/krabka-io/gres) | 1 | agent-lsp in project MCP config | `.mcp.json` |
| [krabka-io/krabka-connect](https://github.com/krabka-io/krabka-connect) | 1 | agent-lsp in project MCP config | `.mcp.json` |
| [krabka-io/krabka-io.github.io](https://github.com/krabka-io/krabka-io.github.io) | 1 | agent-lsp in project MCP config | `.mcp.json` |
| [krabka-io/krabka-operator](https://github.com/krabka-io/krabka-operator) | 1 | agent-lsp in project MCP config | `.mcp.json` |
| [krabka-io/krabka-schema-registry](https://github.com/krabka-io/krabka-schema-registry) | 1 | agent-lsp in project MCP config | `.mcp.json` |
| [krabka-io/krabka-streams-rs](https://github.com/krabka-io/krabka-streams-rs) | 1 | agent-lsp in project MCP config | `.mcp.json` |
| [OKHP3/askjamie-foundry](https://github.com/OKHP3/askjamie-foundry) | 1 | Vendors agent-lsp skills | `lsp-safe-edit SKILL.md` |
| [aashutosh396/mindpalace](https://github.com/aashutosh396/mindpalace) | 0 | Vendors the agent-lsp skill | `_skillforge/MANIFEST.json` |
| [bit0rez/gentoo_overlay](https://github.com/bit0rez/gentoo_overlay) | 0 | Gentoo ebuild for agent-lsp | `dev-misc/agent-lsp/agent-lsp-0.19.2.ebuild` |
| [Borgvall/Decanter](https://github.com/Borgvall/Decanter) | 0 | agent-lsp in project MCP config | `.mcp.json` |
| [dwmuller/DFCompanion](https://github.com/dwmuller/DFCompanion) | 0 | agent-lsp as the MCP server in Cline (TypeScript and JSON language servers) | `.vscode/cline_mcp_settings.json` |
| [krabka-io/krabka-cli](https://github.com/krabka-io/krabka-cli) | 0 | agent-lsp in project MCP config | `.mcp.json` |
| [krabka-io/krabka-client-rs](https://github.com/krabka-io/krabka-client-rs) | 0 | agent-lsp in project MCP config | `.mcp.json` |
| [krabka-io/krabka-gateway](https://github.com/krabka-io/krabka-gateway) | 0 | agent-lsp in project MCP config | `.mcp.json` |
| [krabka-io/krabka-o11y-demo](https://github.com/krabka-io/krabka-o11y-demo) | 0 | agent-lsp in project MCP config | `.mcp.json` |
| [krabka-io/krabka-protocol](https://github.com/krabka-io/krabka-protocol) | 0 | agent-lsp in project MCP config | `.mcp.json` |
| [krabka-io/krabka-rebalancer](https://github.com/krabka-io/krabka-rebalancer) | 0 | agent-lsp in project MCP config | `.mcp.json` |
| [krabka-io/krabka-streams-go](https://github.com/krabka-io/krabka-streams-go) | 0 | agent-lsp in project MCP config | `.mcp.json` |
| [krabka-io/krabka-streams-java](https://github.com/krabka-io/krabka-streams-java) | 0 | agent-lsp in project MCP config | `.mcp.json` |
| [krabka-io/tooling](https://github.com/krabka-io/tooling) | 0 | agent-lsp in project MCP config | `.mcp.json` |
| [leafclick/codex-universal](https://github.com/leafclick/codex-universal) | 0 | agent-lsp installed in its Codex image | `Dockerfile.generic` |
| [nauxi-xl/trellis-template](https://github.com/nauxi-xl/trellis-template) | 0 | agent-lsp MCP server and /lsp skills in a multi-agent template; nightly CI checks agent-lsp releases | `.mcp.json` |
| [PCSchmidt/Syntaris](https://github.com/PCSchmidt/Syntaris) | 0 | Vendors agent-lsp skills | `lsp-safe-edit SKILL.md` |
| [reddata997327/mcode](https://github.com/reddata997327/mcode) | 0 | Embeds the agent-lsp skills verbatim in its Rust skill module | `cli/mcode/skills/dev/lsp/skill.rs` |
| [selfagency/bifrost-docker](https://github.com/selfagency/bifrost-docker) | 0 | agent-lsp installed in its Docker image | `Dockerfile` |
| [TDQUOC/TDQ-Workflow](https://github.com/TDQUOC/TDQ-Workflow) | 0 | Setup script installs agent-lsp releases | `scripts/tdq_setup.py` |
| [TDQUOC/TDQ-Workflow-Antigravity](https://github.com/TDQUOC/TDQ-Workflow-Antigravity) | 0 | Setup script installs agent-lsp from releases and registers it as the MCP server | `docs/tdq/artifacts/2026-11-03-1420-phoi-hop-cong-cu/baseline/scripts/tdq_setup.py` |
| [teaglebuilt/platform-agents](https://github.com/teaglebuilt/platform-agents) | 0 | Agent plugin that packages agent-lsp as an MCP server (TypeScript language server) with a semantic-navigation skill | `plugins/agent-lsp/mcp.json` |
| Individual developers (12) | | Personal setups: dotfiles, homelab and Nix configurations | |

## mcp-assert

| Repository | Stars | How it is used | Evidence |
|---|---|---|---|
| [WYRE-AI/autotask-mcp](https://github.com/WYRE-AI/autotask-mcp) | 67 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/connectwise-manage-mcp](https://github.com/WYRE-AI/connectwise-manage-mcp) | 35 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/ninjaone-mcp](https://github.com/WYRE-AI/ninjaone-mcp) | 32 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/itglue-mcp](https://github.com/WYRE-AI/itglue-mcp) | 18 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/cipp-mcp](https://github.com/WYRE-AI/cipp-mcp) | 15 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/datto-rmm-mcp](https://github.com/WYRE-AI/datto-rmm-mcp) | 6 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/proofpoint-mcp](https://github.com/WYRE-AI/proofpoint-mcp) | 6 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/action1-mcp](https://github.com/WYRE-AI/action1-mcp) | 5 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/halopsa-mcp](https://github.com/WYRE-AI/halopsa-mcp) | 5 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/syncro-mcp](https://github.com/WYRE-AI/syncro-mcp) | 4 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/hudu-mcp](https://github.com/WYRE-AI/hudu-mcp) | 3 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/huntress-mcp](https://github.com/WYRE-AI/huntress-mcp) | 3 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/superops-mcp](https://github.com/WYRE-AI/superops-mcp) | 3 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/auvik-mcp](https://github.com/WYRE-AI/auvik-mcp) | 2 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/qbo-mcp](https://github.com/WYRE-AI/qbo-mcp) | 2 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/atera-mcp](https://github.com/WYRE-AI/atera-mcp) | 1 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/avanan-mcp](https://github.com/WYRE-AI/avanan-mcp) | 1 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/connectwise-automate-mcp](https://github.com/WYRE-AI/connectwise-automate-mcp) | 1 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/inforcer-mcp](https://github.com/WYRE-AI/inforcer-mcp) | 1 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/kaseya-quote-manager-mcp](https://github.com/WYRE-AI/kaseya-quote-manager-mcp) | 1 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/mimecast-mcp](https://github.com/WYRE-AI/mimecast-mcp) | 1 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/abnormal-mcp](https://github.com/WYRE-AI/abnormal-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/connectwise-cpq-mcp](https://github.com/WYRE-AI/connectwise-cpq-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/crewhu-mcp](https://github.com/WYRE-AI/crewhu-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/domotz-mcp](https://github.com/WYRE-AI/domotz-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/freshdesk-mcp](https://github.com/WYRE-AI/freshdesk-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/ironscales-mcp](https://github.com/WYRE-AI/ironscales-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/knowbe4-mcp](https://github.com/WYRE-AI/knowbe4-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/liongard-mcp](https://github.com/WYRE-AI/liongard-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/mailprotector-mcp](https://github.com/WYRE-AI/mailprotector-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/mcp-eval-baseline](https://github.com/WYRE-AI/mcp-eval-baseline) | 0 | Composite action wrapping mcp-assert-action | `action.yml` |
| [WYRE-AI/reusable-workflows](https://github.com/WYRE-AI/reusable-workflows) | 0 | Release workflow runs mcp-assert | `.github/workflows/mcp-server-release.yml` |
| [WYRE-AI/rocketcyber-mcp](https://github.com/WYRE-AI/rocketcyber-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/rootly-mcp](https://github.com/WYRE-AI/rootly-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/saas-alerts-mcp](https://github.com/WYRE-AI/saas-alerts-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/salesbuildr-mcp](https://github.com/WYRE-AI/salesbuildr-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/scalepad-mcp](https://github.com/WYRE-AI/scalepad-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/sherweb-mcp](https://github.com/WYRE-AI/sherweb-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/spamtitan-mcp](https://github.com/WYRE-AI/spamtitan-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [WYRE-AI/xero-mcp](https://github.com/WYRE-AI/xero-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |
| [wyre-technology/.github](https://github.com/wyre-technology/.github) | 0 | Shared reusable mcp-assert workflow | `.github/workflows/mcp-assert.yml` |
| [wyre-technology/afkbot-mcp](https://github.com/wyre-technology/afkbot-mcp) | 0 | mcp-assert in CI via the shared workflow | `.github/workflows/mcp-assert.yml` |

## GCP emulators

| Repository | Stars | How it is used | Evidence |
|---|---|---|---|
| [apereo/cas](https://github.com/apereo/cas) | 11,427 | Secret Manager emulator in CI | `ci/tests/gcp/run-gcp-server.sh` |
| [flipt-io/flipt](https://github.com/flipt-io/flipt) | 4,973 | Secret Manager emulator in integration tests | `build/testing/integration.go` |
| [camunda/camunda](https://github.com/camunda/camunda) | 4,391 | Secret Manager emulator in end-to-end tests | `secret-store/.../SecretManagerEmulatorContainer.java` |
| [akash-network/console](https://github.com/akash-network/console) | 275 | KMS emulator in the dev stack | `packages/docker/docker-compose.dev.yml` |
| [Consensys-Incorporated/web3signer](https://github.com/Consensys-Incorporated/web3signer) | 272 | Secret Manager emulator for GCP acceptance tests in CI (Testcontainers) | `gradle/versions.gradle` |
| [qamarudeenm/minisky](https://github.com/qamarudeenm/minisky) | 61 | Secret Manager service in a local GCP emulator | `docker/secretmanager.Dockerfile` |
| [reagento/dature](https://github.com/reagento/dature) | 61 | Secret Manager and IAM emulators in integration tests | `tests/integration/sources/gcp_secret_manager/` |
| [adorsys/status-list-server](https://github.com/adorsys/status-list-server) | 28 | Secret Manager emulator in Rust integration tests | `tests/gcp_secrets_manager.rs` |
| [mpyw/suve](https://github.com/mpyw/suve) | 19 | Secret Manager emulator in test environments | `compose.yaml` |
| [octelium/octelium-ee](https://github.com/octelium/octelium-ee) | 6 | KMS emulator in the end-to-end test harness for Google Cloud KMS support, run in Kubernetes | `cluster/e2e/harness/gcpkms_cluster.go` |
| [mferretti/SeedStream](https://github.com/mferretti/SeedStream) | 5 | Secret Manager emulator in integration tests | `GoogleSecretManagerResolverIT.java` |
| [farmisen/zuul](https://github.com/farmisen/zuul) | 3 | Secret Manager emulator (built from a fork) in Docker Compose | `docker-compose.emulator.yml` |
| [G-man3207/Kronik](https://github.com/G-man3207/Kronik) | 2 | KMS emulator (pinned by digest) in end-to-end key tests across four key-management backends | `scripts/e2e-keys.py` |
| [lagdo/dbadmin-mono](https://github.com/lagdo/dbadmin-mono) | 2 | Secret Manager emulator in Docker Compose | `docker/compose-secrets/docker-compose.yml` |
| [2026-2-MCC2/Projeto2](https://github.com/2026-2-MCC2/Projeto2) | 1 | Secret Manager emulator in the local Docker Compose stack | `src/Backend/docker-compose.yml` |
| [wtnabe/bindan](https://github.com/wtnabe/bindan) | 1 | Secret Manager emulator in the test compose stack, alongside fake-gcs-server and Google's Firestore emulator | `compose.yml` |
| [copyleftdev/veil-sdk](https://github.com/copyleftdev/veil-sdk) | 0 | Secret Manager emulator (dual image, pinned by digest) started by the provider gym script that tests the SDK against Google Secret Manager | `sdk/scripts/provider_gym.py` |
| [MakeForge/Clapi](https://github.com/MakeForge/Clapi) | 0 | Secret Manager emulator in the QA test compose stack for Google Secret Manager integration tests | `qa-tests/docker/secret-managers-compose.yml` |
| [paulgrammer/ergo](https://github.com/paulgrammer/ergo) | 0 | Secret Manager emulator in the integration test stack and the cloud example for the Google Secret Manager backend of its secrets library | `secrets/test/docker-compose.yml` |
| [timmyspurs12/ponte](https://github.com/timmyspurs12/ponte) | 0 | KMS emulator (REST) in an isolated CI job that runs a live acceptance suite against it and checks the container is removed afterwards | `.github/workflows/emulator-kms.yml` |

## claudewatch

| Repository | Stars | How it is used | Evidence |
|---|---|---|---|
| Individual developers (2) | | Personal setups: dotfiles, homelab and Nix configurations | |

## Adopters without a public repository

| Project | Adopter | How it is used |
|---|---|---|
| GCF | [Open Data Products SDK](https://opendataproducts.org/sdk/) (Linux Foundation) | GCF sidecars for ODPC and ODPG workflows |
| GCF | SkyElite (SkyElite team) | GCF for cross-agent context in a LangGraph multi-agent travel planner |

Using one of these projects? Open an issue or pull request on the project's repository and it will be added here.
