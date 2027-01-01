# Changelog

## [0.9.2](https://github.com/langchain-ai/langsmith-cli/compare/v0.9.1...v0.9.2) (2027-01-01)


### Features

* **auth,channels,sandboxdeployments,mda:** keyless runtime service accounts via proxy callback, self-thread access, and sandbox Slack unblock ([d44018e](https://github.com/langchain-ai/langsmith-cli/commit/d44018e6fa6524d82ac888b09805b070b1b477b7))
* **azure:** add the PROD and DEV tier to Azure data planes ([5d6bf38](https://github.com/langchain-ai/langsmith-cli/commit/5d6bf383c555d1ac87408b710980c4d9463116ce))
* **connector:** add an allow-only relay policy ([070b191](https://github.com/langchain-ai/langsmith-cli/commit/070b19188c7075d98b710df4a153463a07ba424e))
* **sandbox-deployments:** share one sandbox per environment and run task tools on the platform ([c3c5c3d](https://github.com/langchain-ai/langsmith-cli/commit/c3c5c3d9cc1cd76fee871e15f71527fc16ce9e10))
* **sandboxdeployments:** cut over poorwill public API to thread events, dotted SSE, flat metadata, and RFC 7807 errors ([11cb5d3](https://github.com/langchain-ai/langsmith-cli/commit/11cb5d3ea77cd1d197c455a9f4944e64e1180286))


### Bug Fixes

* **cli:** do not expand shell env vars when reading LangSmith credentials from .env ([9247fba](https://github.com/langchain-ai/langsmith-cli/commit/9247fba45634aaf9b5702cd16080a502044bf7c0))
* **feedback:** keep presigned feedback tokens working after the run leaves Redis ([e3b126d](https://github.com/langchain-ai/langsmith-cli/commit/e3b126d8a8e476fd626d7a28504ac6bff87d2f93))
* **gateway:** block workspace secrets sent outside their allowed hosts by default ([83146d5](https://github.com/langchain-ai/langsmith-cli/commit/83146d5e0f3149f05f2149f439250d8e43ffd8be))
* **mda:** raise deepagents and langchain-openai floors for gateway prompt caching ([dfa3f9f](https://github.com/langchain-ai/langsmith-cli/commit/dfa3f9f9a50c5730185cbc7d79d648ababfd31ac))


### Chores

* **deps:** bump the minor-and-patch group across 2 directories with 9 updates ([add2b6f](https://github.com/langchain-ai/langsmith-cli/commit/add2b6fba00daf8e24eaa9f7c3e8f55c8a2c94cf))


### Build System

* **deps:** build against langsmith-go a54945f0a8a0 ([14d6436](https://github.com/langchain-ai/langsmith-cli/commit/14d6436ee356792fc0c6606d04b571b0ae3e01fc))

## [0.9.1](https://github.com/langchain-ai/langsmith-cli/compare/v0.9.0...v0.9.1) (2026-12-24)


### Features

* **cli:** list and call Tool Gateway MCP tools with `langsmith tools` ([e0f805a](https://github.com/langchain-ai/langsmith-cli/commit/e0f805a58319fb2a0af7d6820a746be61d55cf86))
* **mda:** preserve Agent Server thread retention settings ([0ec0794](https://github.com/langchain-ai/langsmith-cli/commit/0ec07944b6131c23c9640011d68574e7197d9132))
* **tracing:** expose custom views in the CLI ([a1662e8](https://github.com/langchain-ai/langsmith-cli/commit/a1662e82f31f649ad13c7a6756d6d56c04790df9))


### Bug Fixes

* **cli:** look up run projects for examples create --from-run instead of reading v1 ([43e9c5a](https://github.com/langchain-ai/langsmith-cli/commit/43e9c5a06de29fdc730c627ecee3dc955344baf7))
* **mda:** sync Go CLI dependency minimums with the Rust crate ([ee19f8c](https://github.com/langchain-ai/langsmith-cli/commit/ee19f8cf5b39f36d7d8a8e293f13d97417257549))


### Build System

* **deps:** build against langsmith-go 2e84004eed82 ([3092952](https://github.com/langchain-ai/langsmith-cli/commit/30929529a8bb100142d7d41dda9cb92cde00a7fc))

## [0.9.0](https://github.com/langchain-ai/langsmith-cli/compare/v0.8.0...v0.9.0) (2026-12-21)


### ⚠ BREAKING CHANGES

* **sdk:** escape Go SDK path params and drop the CLI's end-user ID escaping

### Features

* **annotation-queues:** delete queue items by run ID ([9e36e93](https://github.com/langchain-ai/langsmith-cli/commit/9e36e934cf2dc7318676c5290f05d63ae14a5e8a))
* **annotation-queues:** expose queue reviewers in the SDKs, CLI and MCP ([b939921](https://github.com/langchain-ai/langsmith-cli/commit/b939921bfbb4f4ed1831c7bfdf2a1b592c835c2d))
* **cli:** add agent-server, the LangGraph CLI ported to Go (experimental) ([41e2081](https://github.com/langchain-ai/langsmith-cli/commit/41e2081f2e74f8db75a91c1919d985ab4e8b7706))
* **cli:** add projects update-v2 and deprecate projects update ([c77ba6c](https://github.com/langchain-ai/langsmith-cli/commit/c77ba6ce85b90df8e8a8b9e6cac40fe8777d39a3))
* **cli:** expose audit logs in the SDKs, CLI and MCP catalog ([e4cf1f9](https://github.com/langchain-ai/langsmith-cli/commit/e4cf1f952187a3d0e366e7f7cf8adc4a1f9185fe))
* **cli:** expose dataset versions in the SDKs, CLI and MCP catalog ([6e7b7eb](https://github.com/langchain-ai/langsmith-cli/commit/6e7b7eb242b49f72e723123df4787a19e9cb2fd0))
* **cli:** expose run rule create as evaluators create-rule ([5f972c9](https://github.com/langchain-ai/langsmith-cli/commit/5f972c92485a58f4a0791a72369cbb00f68f5471))
* **cli:** expose the runs users query in the SDKs, CLI and MCP catalog ([fbfe0a2](https://github.com/langchain-ai/langsmith-cli/commit/fbfe0a25e5be8b697e7d91652136897606b82e30))
* **cli:** read projects and experiments from GET /api/v2/sessions ([763fd43](https://github.com/langchain-ai/langsmith-cli/commit/763fd4322f839285458cd0cebe6420a29fd43fa9))
* **cli:** warn on projects delete output change and deprecated datasets splits create ([b9b5b16](https://github.com/langchain-ai/langsmith-cli/commit/b9b5b16c795e0b239697861bb8662ae8eceb26cb))
* **deprecation:** require a migration guide link on every new deprecation ([cd8b195](https://github.com/langchain-ai/langsmith-cli/commit/cd8b19599855d878b4c28c4a13bf126123db5ac8))
* **mda:** deploy records, subscribes and keeps only the GitHub orgs a channel names ([c1774a0](https://github.com/langchain-ai/langsmith-cli/commit/c1774a09538a46bb501e9f2a6af8fd30b29fe56b))
* **mda:** let langsmith mda deploy have LangSmith create the Slack app ([be2f4b5](https://github.com/langchain-ai/langsmith-cli/commit/be2f4b5380e303e6b8e8c0c0862af04aba06e28e))
* **mda:** standardize the coding-agent prompt for managed agents ([c96abe4](https://github.com/langchain-ai/langsmith-cli/commit/c96abe4dd6c9ed3a31c0b6fe529e7be984f3460d))
* **sandboxes:** 7-day sandbox memory lifetime, enforced per workspace by flag, warn-only by default ([cc9c247](https://github.com/langchain-ai/langsmith-cli/commit/cc9c247bf64f1eeef6d21e1091cfbcd078a337d2))
* **sandboxes:** support shared RWX mounts for CladeFS volumes ([3b1bc1e](https://github.com/langchain-ai/langsmith-cli/commit/3b1bc1e315f2ce45d4250dfaf1bf7f2af917b07a))


### Bug Fixes

* **cli:** accept --output on generated commands ([2f3bb5d](https://github.com/langchain-ai/langsmith-cli/commit/2f3bb5dea50b41dbedc3b55db96e3cf56843bd3d))
* **cli:** page list commands when --limit exceeds the server page cap ([61e5af2](https://github.com/langchain-ai/langsmith-cli/commit/61e5af2fa293a35e5f254ca54ada4f3e97a602ab))
* **mda:** ask Agent Auth for GitHub repositories only when the channel names some ([b0135c6](https://github.com/langchain-ai/langsmith-cli/commit/b0135c62e034e6aacd5c4ad9fb4da89a587b5233))
* **mda:** give the GitHub App report more time than other Agent Auth requests ([0c7a97a](https://github.com/langchain-ai/langsmith-cli/commit/0c7a97aecc4c1d7fa9127a067087f2f51d5a589f))
* **mda:** on the Channel Service, record and subscribe only MDA_GITHUB_APP_INSTALLATION_ID's GitHub installation when it's set ([4994608](https://github.com/langchain-ai/langsmith-cli/commit/4994608e82ab5ca4694ae3ff34e108046430fac5))
* **sdk:** accept 204 and empty bodies on Go SDK methods that expect a result ([3f940b8](https://github.com/langchain-ai/langsmith-cli/commit/3f940b8a6582d37804c6a7ac2fdff6834661d936))
* **sdk:** escape Go SDK path params and drop the CLI's end-user ID escaping ([6e7b7eb](https://github.com/langchain-ai/langsmith-cli/commit/6e7b7eb242b49f72e723123df4787a19e9cb2fd0))


### Documentation

* **runs:** document v2 runs query time bounds and 401-day limit ([db35fc7](https://github.com/langchain-ai/langsmith-cli/commit/db35fc75b48475e81091c2b36d4937263d9622c8))
* use v2 filters in query API references ([f673e5f](https://github.com/langchain-ai/langsmith-cli/commit/f673e5f9a2c4a690476dd54d959ea3fc2567bef0))


### Build System

* **deps:** build against langsmith-go c4637fdf36f0 ([d36f1ef](https://github.com/langchain-ai/langsmith-cli/commit/d36f1efafdb67d3288b033e4c8029f2551287f07))
* **deps:** build against langsmith-go e51b14225342 ([463c27b](https://github.com/langchain-ai/langsmith-cli/commit/463c27bd6706c251f7ceec8a67cec281f63ff594))

## [0.8.0](https://github.com/langchain-ai/langsmith-cli/compare/v0.7.3...v0.8.0) (2026-12-16)


### ⚠ BREAKING CHANGES

* **annotation-queues:** items.list returns ItemsBidirectionalCursorGetPagination instead of ItemsCursorGetPagination in Python, TypeScript and Go

### Features

* add cursor-paginated workspaces listing ([df53513](https://github.com/langchain-ai/langsmith-cli/commit/df535139f04e058a56b4be26df4278647ff5c3a4))
* **annotation-queues:** expose previous_cursor on items.list pages ([a30147d](https://github.com/langchain-ai/langsmith-cli/commit/a30147d8d95ab3a99687296b3cdc4c4e73b0f0f3))
* **annotation-queues:** items.list returns ItemsBidirectionalCursorGetPagination instead of ItemsCursorGetPagination in Python, TypeScript and Go ([a30147d](https://github.com/langchain-ai/langsmith-cli/commit/a30147d8d95ab3a99687296b3cdc4c4e73b0f0f3))
* **cli:** add --dry-run to every delete command ([8d6a4d6](https://github.com/langchain-ai/langsmith-cli/commit/8d6a4d691724dbfada261ef7e730c8e179823afc))
* **cli:** add workspace-secrets commands ([d77ef83](https://github.com/langchain-ai/langsmith-cli/commit/d77ef83d0d31f35e549817c46a94c604cf3f8371))
* **cli:** expose project end users in the SDKs, CLI and MCP catalog ([71b1743](https://github.com/langchain-ai/langsmith-cli/commit/71b174352cff709d2750df23b7a517141e4d0c32))
* **cli:** expose prompt repos and commits in the CLI and MCP catalog ([71b1743](https://github.com/langchain-ai/langsmith-cli/commit/71b174352cff709d2750df23b7a517141e4d0c32))
* **cli:** re-implement the mda CLI as `langsmith mda` ([a4646bd](https://github.com/langchain-ai/langsmith-cli/commit/a4646bd6c96d1f0f71960cfe9035375fa3c62964))
* **cli:** stream SQL query results as they arrive ([642348e](https://github.com/langchain-ai/langsmith-cli/commit/642348e92d5973a9b0a0fd7acb5e2a69b5d35c3b))
* **evaluators:** create raven-1 trajectory model evaluators in one API call ([3892de6](https://github.com/langchain-ai/langsmith-cli/commit/3892de62dee3a874cffd78703848b862245d836e))
* **fleet:** publish agent and thread operations and generate them in the SDKs ([d29a1dc](https://github.com/langchain-ai/langsmith-cli/commit/d29a1dc96ed96c2dad6c864d9de0a705e007ffb0))
* record which rule added each annotation queue item ([019dc80](https://github.com/langchain-ai/langsmith-cli/commit/019dc808813cf964d63c0f3cc82c835f0f257c4c))
* **run-rules:** turn off rules whose saved filter SmithDB rejects [closes LSO-5316] ([21927ba](https://github.com/langchain-ai/langsmith-cli/commit/21927ba142e92fead2eec19964c9ec7d4a9bd449))
* **smithdb:** support PostgreSQL extended queries in the gateway ([2471849](https://github.com/langchain-ai/langsmith-cli/commit/247184939b51b157ac8b01bf50a781942d1a5272))


### Bug Fixes

* **cli:** keep API nulls in explorer rows loaded after the first page ([c581f88](https://github.com/langchain-ai/langsmith-cli/commit/c581f8889226a10daa6c6881f95195f55dc5c644))
* **cli:** pass value flags to hasHelpFlag in escapeGeneratedPathArgs ([71b1743](https://github.com/langchain-ai/langsmith-cli/commit/71b174352cff709d2750df23b7a517141e4d0c32))
* **cli:** retry v2 queries with a shorter window when the server rejects it as too long ([60eb515](https://github.com/langchain-ai/langsmith-cli/commit/60eb5153573d463f8249e796a10a33448e1564fb))
* **cli:** write --output files in any format and page past server limit caps ([60eb515](https://github.com/langchain-ai/langsmith-cli/commit/60eb5153573d463f8249e796a10a33448e1564fb))


### Refactors

* **go:** apply Go 1.27 go fix modernizers to infra-owned and soft-owned code ([a0d949b](https://github.com/langchain-ai/langsmith-cli/commit/a0d949b0985136481914e201870243e368c67677))


### Build System

* **deps:** build against langsmith-go 36fcc53f3301 ([77859f9](https://github.com/langchain-ai/langsmith-cli/commit/77859f94d68f8c4352c814face28d23a35c7483a))
* **deps:** build against langsmith-go 678f50d16d11 ([83a3e6f](https://github.com/langchain-ai/langsmith-cli/commit/83a3e6ffadefe25ef7f2a845e41683feb482bf08))
* **deps:** build against langsmith-go 69c99b12ece0 ([7c7905c](https://github.com/langchain-ai/langsmith-cli/commit/7c7905c9bcaf36b89cc0e29c031118c5a07083f5))
* upgrade Go to 1.27.5 everywhere ([de87def](https://github.com/langchain-ai/langsmith-cli/commit/de87def78241922b7af2edb073f02576295d6532))

## [0.7.3](https://github.com/langchain-ai/langsmith-cli/compare/v0.7.2...v0.7.3) (2026-12-11)


### Features

* **annotation-queues:** let backward item lists start from the end ([3e87456](https://github.com/langchain-ai/langsmith-cli/commit/3e8745601f02f7bd044274d74b1b8a9d3d4d0250))
* **byoc:** accept a custom hostname for Azure data planes ([868ddb5](https://github.com/langchain-ai/langsmith-cli/commit/868ddb5944dd074063205bc803f15a90069e96b9))
* **cli,mcp:** let agents create tracing projects ([29254b5](https://github.com/langchain-ai/langsmith-cli/commit/29254b53df39bade616fa88abee600389ccc9020))
* **cli:** expose organization model prices in the SDKs, CLI and MCP catalog ([12c8ec7](https://github.com/langchain-ai/langsmith-cli/commit/12c8ec774c09033324cba879d499d45cd3ae20e3))
* **cli:** expose user groups in the SDKs, CLI and MCP catalog ([874f0f0](https://github.com/langchain-ai/langsmith-cli/commit/874f0f02d9b77a89c52fe370387912b8dac08d62))
* **cli:** hint langsmith setup when a coding agent has no LangSmith skills ([84b16b9](https://github.com/langchain-ai/langsmith-cli/commit/84b16b9740d110bf6e8ca3ddaf2c7959edf43875))
* **cli:** page trace runs by cursor on v2 ([bf8d12c](https://github.com/langchain-ai/langsmith-cli/commit/bf8d12cf854aeba20b5891be7f39c936eddf8daf))
* **cli:** report whether the calling agent has the LangSmith skills installed ([0fd3489](https://github.com/langchain-ai/langsmith-cli/commit/0fd3489d90a2b53a17d68afe3bfb80271c5814fc))
* **cli:** say how to upgrade when a request hits a plan limit ([397fe97](https://github.com/langchain-ai/langsmith-cli/commit/397fe973593f611177a44f5f1c47f521c1111340))
* **cli:** warn on renamed generated flags and v1-only run reads ([d467655](https://github.com/langchain-ai/langsmith-cli/commit/d467655986760f4c0c67f0ca82537804b36fe8a8))
* **sessions:** add Go v2 project delete routes ([6f2771f](https://github.com/langchain-ai/langsmith-cli/commit/6f2771f9a6154e3d6611e0511cfa45eb45230d05))
* **tracing:** allow read-only API calls from trace custom views ([80d6e26](https://github.com/langchain-ai/langsmith-cli/commit/80d6e2675c5e63865b192351d593dd8a86655652))


### Bug Fixes

* **cli:** hint at an old server when a generated command gets a 404 ([507219a](https://github.com/langchain-ai/langsmith-cli/commit/507219af300f6281d1e0e616136aac6bff627265))
* **cli:** keep example metadata and null fields on dataset upload ([6f2771f](https://github.com/langchain-ai/langsmith-cli/commit/6f2771f9a6154e3d6611e0511cfa45eb45230d05))
* **cli:** print [] instead of null for empty lists ([6f2771f](https://github.com/langchain-ai/langsmith-cli/commit/6f2771f9a6154e3d6611e0511cfa45eb45230d05))
* **cli:** say what to try when trace get can't find a trace ([80d6e26](https://github.com/langchain-ai/langsmith-cli/commit/80d6e2675c5e63865b192351d593dd8a86655652))
* **cli:** show the feedback hint after any failed command ([61c351b](https://github.com/langchain-ai/langsmith-cli/commit/61c351be2ca7e43704eb87a36d7c9e56d2169b95))
* **cli:** use one name per command in help and generated operations ([12c8ec7](https://github.com/langchain-ai/langsmith-cli/commit/12c8ec774c09033324cba879d499d45cd3ae20e3))
* **cli:** warn about the Jan 11 brownouts on examples create --from-run ([bf8d12c](https://github.com/langchain-ai/langsmith-cli/commit/bf8d12cf854aeba20b5891be7f39c936eddf8daf))


### Documentation

* **sql:** describe the SQL dialect for query_sql and sql query ([6f2771f](https://github.com/langchain-ai/langsmith-cli/commit/6f2771f9a6154e3d6611e0511cfa45eb45230d05))


### Build System

* **deps:** build against langsmith-go 2714f16faecf ([4a039c0](https://github.com/langchain-ai/langsmith-cli/commit/4a039c0a1e1fd3a44c3415f40035b9638bb16a06))
* **deps:** build against langsmith-go c1f4b3061cd9 ([3be8157](https://github.com/langchain-ai/langsmith-cli/commit/3be815740383bfb8f7f0e63da4854938ccbd7882))
* **deps:** refresh Python SDK locks for the orjson migration ([79c3d59](https://github.com/langchain-ai/langsmith-cli/commit/79c3d5930793bcd492207afd089005de80b63484))

## [0.7.2](https://github.com/langchain-ai/langsmith-cli/compare/v0.7.1...v0.7.2) (2026-12-08)


### Features

* **cli:** accept --skill to tag usage by agent skill ([af7b11b](https://github.com/langchain-ai/langsmith-cli/commit/af7b11b44a17565344816fcfbcd7fb7e627693d9))
* **cli:** add a topic index and per-topic output to docs agents ([eb6e7a2](https://github.com/langchain-ai/langsmith-cli/commit/eb6e7a202fc0dc3db05f34288e7271741feab3ff))
* **cli:** show traces `traces messages` skipped ([6945555](https://github.com/langchain-ai/langsmith-cli/commit/694555537822ad6f7b06c75a3c8c0a546b3c6cdf))


### Build System

* **deps:** build against langsmith-go 8eb7234d38c6 ([e19df47](https://github.com/langchain-ai/langsmith-cli/commit/e19df479e0a8388ea9ca106706aa3147db6e8c42))

## [0.7.1](https://github.com/langchain-ai/langsmith-cli/compare/v0.7.0...v0.7.1) (2026-12-04)


### Features

* add Azure OpenAI as a decision-model provider ([513cdab](https://github.com/langchain-ai/langsmith-cli/commit/513cdaba391d982ca35bf80088c795b9a364d6db))
* **sandboxes:** publish the sandbox architecture field ([9fecd6b](https://github.com/langchain-ai/langsmith-cli/commit/9fecd6bb2603a0e266eab47eabba8f46f4613cf4))
* **sql:** stream SQL query results on request ([e08ee55](https://github.com/langchain-ai/langsmith-cli/commit/e08ee55dd3171a179377838da225ae3fa3f17b3c))


### Bug Fixes

* **annotation-queues:** restore legacy single-review completion for service accounts ([a03449d](https://github.com/langchain-ai/langsmith-cli/commit/a03449d6fcbac50ffdebb72c777a911e4125adae))

## [0.7.0](https://github.com/langchain-ai/langsmith-cli/compare/v0.6.0...v0.7.0) (2026-12-04)


### ⚠ BREAKING CHANGES

* **cli:** sandboxes ssh-setup adds the key instead of overwriting authorized_keys

### Features

* **annotation-queues:** separate Disagreed from Completed in the review sidebar and queue Overview ([2489fb3](https://github.com/langchain-ai/langsmith-cli/commit/2489fb3824a40e92d5543e437dfec1344831bdb3))
* **authz:** switch checks to the renamed permissions [resolves ENT-2053] ([1079052](https://github.com/langchain-ai/langsmith-cli/commit/1079052bce0089e74c4101ab2299fea64afb78b6))
* **cli:** add replay to re-run failed production traces against a fix ([553bd47](https://github.com/langchain-ai/langsmith-cli/commit/553bd47052d44f1ca9964667bad688aca829ea75))
* **custom-apps:** generate the Go SDK for custom apps and add `langsmith apps get` ([8528f1d](https://github.com/langchain-ai/langsmith-cli/commit/8528f1d87777f23a7f15376a0ada02c40ab9c850))


### Bug Fixes

* **cli:** sandboxes ssh-setup adds the key instead of overwriting authorized_keys ([1079052](https://github.com/langchain-ai/langsmith-cli/commit/1079052bce0089e74c4101ab2299fea64afb78b6))


### Build System

* **deps:** build against langsmith-go 8c5e9d9663b1 ([31fda41](https://github.com/langchain-ai/langsmith-cli/commit/31fda41e125511a6b71eea8e8df76f241488993f))
* **deps:** build against langsmith-go c8d868835029 ([51df645](https://github.com/langchain-ai/langsmith-cli/commit/51df645c9a9c285af5e0b8ae63e7f20f993e2612))

## [0.6.0](https://github.com/langchain-ai/langsmith-cli/compare/v0.5.1...v0.6.0) (2026-12-01)


### ⚠ BREAKING CHANGES

* **cli:** add --wait and --timeout to sandboxes create and start

### Features

* **annotation-queues:** add open and waiting_on_others item lists ([707f3aa](https://github.com/langchain-ai/langsmith-cli/commit/707f3aa4ce0f72d27174d59499c7c49eee8bdbcf))
* **cli:** add --if-not-exists to datasets, prompt and agents create ([fe7368a](https://github.com/langchain-ai/langsmith-cli/commit/fe7368ae460ca1443f562f6e651a8515142e7b93))
* **cli:** add --json as shorthand for --format json ([3ca6e52](https://github.com/langchain-ai/langsmith-cli/commit/3ca6e528a69ae9fca7a113d0b3ae397db5fd2600))
* **cli:** add --wait and --timeout to sandboxes create and start ([44130b9](https://github.com/langchain-ai/langsmith-cli/commit/44130b93155fc9cc730a628a626453181e718ee5))
* **cli:** add `langsmith gateway wrap` and `gateway models` for the LLM Gateway ([e3b212f](https://github.com/langchain-ai/langsmith-cli/commit/e3b212fd8f6c4690329bfaf14acf51acbfd33c4a))
* **cli:** create examples from runs (ADX-439) ([5b05b86](https://github.com/langchain-ai/langsmith-cli/commit/5b05b8649e050c18cf3ceb35ca3966cff65487fc))
* **cli:** experiments compare (ADX-438) ([2abe626](https://github.com/langchain-ai/langsmith-cli/commit/2abe626f75684392e237f443ccb0ab417a4a1d47))
* **cli:** experiments run (ADX-437) ([71190f6](https://github.com/langchain-ai/langsmith-cli/commit/71190f6924cc86a21c764b16391aaf71d8dee722))
* **cli:** expose sandbox memory, lifecycle, snapshot, volume and file options ([41bc816](https://github.com/langchain-ai/langsmith-cli/commit/41bc8169a1904610b3ef95c4ff8754fd47a3e599))
* **cli:** map errors to distinct exit codes, opt-in until 1.0 ([aaf9ee5](https://github.com/langchain-ai/langsmith-cli/commit/aaf9ee541b4ef498c21c23d97eadc170580eca96))
* **cli:** name the fix command in not-found, workspace and 403 errors ([5b05b86](https://github.com/langchain-ai/langsmith-cli/commit/5b05b8649e050c18cf3ceb35ca3966cff65487fc))
* **cli:** stderr notes for active profile, truncated lists and default time window ([1e9c326](https://github.com/langchain-ai/langsmith-cli/commit/1e9c3261d073e7c8a95a46d8f04668567fc38ddb))
* **cli:** trace MCP servers through a langsmith mcp proxy ([d41ee34](https://github.com/langchain-ai/langsmith-cli/commit/d41ee34dc65ecc113076419676cd957f3d38e456))
* **cli:** upload whole evaluator files and sandbox code evaluators ([8d4b793](https://github.com/langchain-ai/langsmith-cli/commit/8d4b7930409413565abf5fa9e4d0bae4f8316baf))
* **custom-apps:** answer custom apps errors with problem details ([2dd6af0](https://github.com/langchain-ai/langsmith-cli/commit/2dd6af018bf7f424df0d8366a54c426a792a2e2e))
* **evaluators:** add a trajectory evaluator type for raven-1 ([1214269](https://github.com/langchain-ai/langsmith-cli/commit/12142697313d7906ed3be74255fcbc33b1e6ef6c))
* **sdks:** build sandbox snapshots from a local Dockerfile in the Go SDK and CLI ([41bc816](https://github.com/langchain-ai/langsmith-cli/commit/41bc8169a1904610b3ef95c4ff8754fd47a3e599))


### Bug Fixes

* **cli:** error on unknown subcommands (ADX-435) ([5b05b86](https://github.com/langchain-ai/langsmith-cli/commit/5b05b8649e050c18cf3ceb35ca3966cff65487fc))
* **cli:** find trace get's project through v2, not the deprecated v1 runs query ([0915db0](https://github.com/langchain-ai/langsmith-cli/commit/0915db031d48ae184d75b35fec8042f51529b073))
* **cli:** install the LangChain skills in langsmith setup ([87adf50](https://github.com/langchain-ai/langsmith-cli/commit/87adf50fe509cc79eac1809616d8d1579b19fb42))
* **cli:** install the LangChain skills in langsmith setup ([5b05b86](https://github.com/langchain-ai/langsmith-cli/commit/5b05b8649e050c18cf3ceb35ca3966cff65487fc))
* **cli:** pass session_id to feedback in the agent evals ([cf3b631](https://github.com/langchain-ai/langsmith-cli/commit/cf3b631605c09432150c6448ef22fdc20dc41617))
* **cli:** require --yes for every destructive command (ADX-440) ([0cbfa12](https://github.com/langchain-ai/langsmith-cli/commit/0cbfa12d85431d30973f9e2fd160fb9fc39d58b5))
* gate sandbox nested virtualization behind an entitlement ([366fcf0](https://github.com/langchain-ai/langsmith-cli/commit/366fcf050bbaa7158516fd938447b6fa6b00f220))
* **go:** write the workspace-required auth error as problem details ([de20385](https://github.com/langchain-ai/langsmith-cli/commit/de20385fd5fcd1e882c43e531214b0067ee3c4d6))


### Documentation

* **cli:** document experiments compare, examples from runs and mcp proxy ([73f1f93](https://github.com/langchain-ai/langsmith-cli/commit/73f1f93eecb1da0080e6f21495bc83df8fda568e))


### Refactors

* **cli:** move the CLI's code into the Go SDK module ([499ee54](https://github.com/langchain-ai/langsmith-cli/commit/499ee5492f0cac7468e0b9b1f336bcf8e3265da5))


### Build System

* **deps:** build against langsmith-go 5a67eb267395 ([5094ada](https://github.com/langchain-ai/langsmith-cli/commit/5094ada2501ef726ae80f3c8d5860e7fce97a91b))
* **deps:** build against langsmith-go 5bb9f8108cd7 ([2c51907](https://github.com/langchain-ai/langsmith-cli/commit/2c519077ab802bae4117479f24b2d91a2aa087f7))
* **deps:** build against langsmith-go 7d8cf83be9f8 ([b648bd0](https://github.com/langchain-ai/langsmith-cli/commit/b648bd0b6f55bd04e7f440f9c5f8c1712e761f77))
* **deps:** build against langsmith-go 955ff5243952 ([865d459](https://github.com/langchain-ai/langsmith-cli/commit/865d459cd5478060c1ba122761d1bb9d06fda3d2))
* **deps:** build against langsmith-go a064cf97b6bb ([4cfe34e](https://github.com/langchain-ai/langsmith-cli/commit/4cfe34ed28e16408ab3d242bbe66a2a8e07f8762))
* **deps:** build against langsmith-go ae2b84931dd7 ([4366651](https://github.com/langchain-ai/langsmith-cli/commit/4366651ef37a821a045c7fc3c8e794b9ac29c1ae))
* **deps:** build against langsmith-go fc6275d3084c ([f24ce52](https://github.com/langchain-ai/langsmith-cli/commit/f24ce5225d8021ea9f491df3605da4a6ccda720b))

## [0.5.1](https://github.com/langchain-ai/langsmith-cli/compare/v0.5.0...v0.5.1) (2026-11-20)


### Features

* add opt-in local recovery login for self-hosted SSO ([f7aae8b](https://github.com/langchain-ai/langsmith-cli/commit/f7aae8b0ae6234025f3a8e7a458357b1f95cddaa))
* **annotation-queues:** return agreement on the items list and count ([0f42edb](https://github.com/langchain-ai/langsmith-cli/commit/0f42edba0965ab572d388767a8a136002caa44c4))
* **cli:** count CLI calls by the skill that made them ([2aba04b](https://github.com/langchain-ai/langsmith-cli/commit/2aba04b9f1fbdd326b670a18b268af7484e459b8))
* **cli:** run connectors on a profile's OAuth login ([dd99c4c](https://github.com/langchain-ai/langsmith-cli/commit/dd99c4c10ce86b2d8bdbcbe9232b05fdf64a6344))
* **cli:** surface agent docs and workflows in root help (ADX-436) ([51f0630](https://github.com/langchain-ai/langsmith-cli/commit/51f063032080890a1b5f96b77ebf47c86d5b5cf1))
* **cli:** warn that piped output defaults to JSON in 1.0.0 ([2fd57f9](https://github.com/langchain-ai/langsmith-cli/commit/2fd57f96062ef1656575679f4c6b33f7c10d684c))
* **connections:** personal tunnels any member can create and only their sandboxes can call ([f21ba7a](https://github.com/langchain-ai/langsmith-cli/commit/f21ba7a41bc01481ecda86c50fb5d1132a8ddd36))
* **runs:** add stride to /v2/threads/stats and return thread feedback stats ([ac00d03](https://github.com/langchain-ai/langsmith-cli/commit/ac00d038e2dec10de13f6a83acb3ea0fb6553162))


### Bug Fixes

* **runs:** gate standard runs/query page limits behind FF_RUNS_QUERY_PAGE_LIMITS [closes LSO-5052] ([c3d6269](https://github.com/langchain-ai/langsmith-cli/commit/c3d6269ec15ac73ebd036b634078023e3c34ffbd))


### Documentation

* **cli:** exempt experimental commands from the deprecation window ([0ea8ea2](https://github.com/langchain-ai/langsmith-cli/commit/0ea8ea258fb96bc5f72a886ac5677ba451bc53f1))
* **cli:** show how to find runs by an input field ([b9e1586](https://github.com/langchain-ai/langsmith-cli/commit/b9e1586c1db209b9c9e2cf743ffeae3bad2bd9b2))
* **runs:** mark POST /v2/traces/query as a read [closes LSO-5053] ([f30010e](https://github.com/langchain-ai/langsmith-cli/commit/f30010e558abc3fec3e509379b3a85c9c534475f))

## [0.5.0](https://github.com/langchain-ai/langsmith-cli/compare/v0.4.0...v0.5.0) (2026-11-17)


### ⚠ BREAKING CHANGES

* **sandboxes:** require explicit permissions for sandbox access delegation
* **sandboxes:** add literal and callback proxy attribution

### Features

* **cli,sdk-go:** store profile secrets in the OS keychain ([edd4941](https://github.com/langchain-ai/langsmith-cli/commit/edd4941bb6928aa61ab495fa73bcbca692ece785))
* **cli:** add `langsmith setup` to install LangSmith skills and MCP into coding agents ([a38c362](https://github.com/langchain-ai/langsmith-cli/commit/a38c36291a067a49b75e2af02fd045792fc55ab2))
* **cli:** add deprecation warnings for commands, aliases and flags ([8d9490d](https://github.com/langchain-ai/langsmith-cli/commit/8d9490d72dd0931a2464240a4784cb60a405fe96))
* **cli:** add investigate and verify workflow commands ([aa2488a](https://github.com/langchain-ai/langsmith-cli/commit/aa2488a04a382310bef03853afca2e4c0a66528c))
* **cli:** count dcode as a CLI calling agent ([13d0e8e](https://github.com/langchain-ai/langsmith-cli/commit/13d0e8ebc64a7538cc27c022e44a69d685b6ab76))
* **cli:** expose feedback list and create ([83f45a3](https://github.com/langchain-ai/langsmith-cli/commit/83f45a3c71a40dbd3476f1e9d19014d4b06f0a36))
* **cli:** generate an agent reference from the command tree ([f44b6bd](https://github.com/langchain-ai/langsmith-cli/commit/f44b6bd8522489d88d6b36a62b394d3710402322))
* **cli:** list datasets through GET /api/v2/datasets ([449e5fc](https://github.com/langchain-ai/langsmith-cli/commit/449e5fc6ddaf12feeee8842b9327f05d8b962248))
* **cli:** list evaluator rules with cursor paging ([a1c1faf](https://github.com/langchain-ai/langsmith-cli/commit/a1c1faf9a076d83dde1221562d7f29b1d6304ad1))
* **custom-apps:** ship building blocks in the blank starter ([4b4a905](https://github.com/langchain-ai/langsmith-cli/commit/4b4a905c66766196a3e2eb42eba43d9c97e7fd0d))
* parse AI search in query endpoints ([7f4b77a](https://github.com/langchain-ai/langsmith-cli/commit/7f4b77ac050bc998aff40b25662ebdb07f651ea3))
* **sandboxes:** add literal and callback proxy attribution ([d39ec99](https://github.com/langchain-ai/langsmith-cli/commit/d39ec9981ffa4170ba7618a1d9ca86097b086b87))
* **sandboxes:** require explicit permissions for sandbox access delegation ([62f39c7](https://github.com/langchain-ai/langsmith-cli/commit/62f39c7a8aa193057912d9cc23b2a134266f4719))
* **sandboxes:** restrict header rules to an exact scheme and port ([bb4de49](https://github.com/langchain-ai/langsmith-cli/commit/bb4de494cc2914c2a1d6d9ca98cf41c7cfd66496))
* show total agent count in the table header ([9006758](https://github.com/langchain-ai/langsmith-cli/commit/9006758418d642190d2869592f1c5995278e989e))


### Bug Fixes

* clarify custom app claim move and queue effects ([15d5841](https://github.com/langchain-ai/langsmith-cli/commit/15d584176f7010350280a856898406de334d8a93))
* enable changing Studio no-code agent owners ([9a9462f](https://github.com/langchain-ai/langsmith-cli/commit/9a9462f2a2ef827ac5c76990856d76d1de355ccb))
* **sandboxes:** relaunch Chrome when an extension it launched with is removed ([758544c](https://github.com/langchain-ai/langsmith-cli/commit/758544c5770e697e18ef3a93acfc030f3e6bde43))


### Chores

* **deps:** bump go.opentelemetry.io/otel/sdk from 1.46.0 to 1.47.0 in /cli ([fe32cdb](https://github.com/langchain-ai/langsmith-cli/commit/fe32cdb309ffc1f2c259eccfb96f8398df633933))
* **deps:** bump go.opentelemetry.io/otel/trace from 1.46.0 to 1.47.0 in /cli ([95d31f9](https://github.com/langchain-ai/langsmith-cli/commit/95d31f906cbf9bcdbe9109ceabd70e1fbc4508aa))
* **deps:** bump the minor-and-patch group across 1 directory with 4 updates ([18e84a7](https://github.com/langchain-ai/langsmith-cli/commit/18e84a77eff8e07c9309531ee8ab5a3195b6426b))
* **deps:** bump the minor-and-patch group in /cli with 5 updates ([7eb85af](https://github.com/langchain-ai/langsmith-cli/commit/7eb85aff716703b9915e5119795e19fe92b53ea0))


### Documentation

* clarify public trace query read semantics ([fcda6d9](https://github.com/langchain-ai/langsmith-cli/commit/fcda6d9145fa9785b3050afb06640433e7ec6e90))
* **cli:** document installing the CLI from PyPI ([e1afad3](https://github.com/langchain-ai/langsmith-cli/commit/e1afad3e574f4724daca25795cd7ee9253062187))
* **cli:** note that the PyPI package is not published yet ([6478db9](https://github.com/langchain-ai/langsmith-cli/commit/6478db9338dceec4fcde507364506da12fb592f8))


### Build System

* **cli:** build PyPI platform wheels from the GoReleaser archives ([d1d3f80](https://github.com/langchain-ai/langsmith-cli/commit/d1d3f804a2a81036211ce3e989cc70b66be77bea))

## [0.4.0](https://github.com/langchain-ai/langsmith-cli/compare/v0.3.13...v0.4.0) (2026-11-09)


### ⚠ BREAKING CHANGES

* **api:** hide the Missing sentinel from annotation queue and chart PATCH schemas

### Features

* add evaluator metadata field ([60a3b8d](https://github.com/langchain-ai/langsmith-cli/commit/60a3b8d4f5ac69ffc0a3ce8e9b6f5ec3fb2119f3))
* **cli:** add --jq to every structured command [closes ADX-17] ([663c357](https://github.com/langchain-ai/langsmith-cli/commit/663c35793beaa486d16d610de8ba85fecda1d5ad))
* **cli:** add langsmith datasets:examples update-metadata ([f2180c1](https://github.com/langchain-ai/langsmith-cli/commit/f2180c17848b4f2398c7aa0f322e6f66a683fb19))
* **cli:** cursor pagination on list commands ([b518fa9](https://github.com/langchain-ai/langsmith-cli/commit/b518fa9ea73e90a8e55af315150c0a7177f0b785))
* **cli:** deep links under langsmith apps dev ([4484a5c](https://github.com/langchain-ai/langsmith-cli/commit/4484a5cf430296877468fc6c35d5427e27555ec4))
* **cli:** defer self-update to pip, pipx and uv for wheel installs ([c86ccbe](https://github.com/langchain-ai/langsmith-cli/commit/c86ccbe84a5fab8d684989fd46e06abe53245292))
* **cli:** expose SQL queries with the released Go SDK ([4a04187](https://github.com/langchain-ai/langsmith-cli/commit/4a04187055ae7ec4fbb71a86e162cbacbb1678d0))
* **cli:** trace get works without --project on Cloud too ([13646f5](https://github.com/langchain-ai/langsmith-cli/commit/13646f52a91e7f4d4dc64f009e0311d4b0409962))
* **coding-agents:** GitLab merge requests as outcomes via Engine's GitLab connection ([84ce9ad](https://github.com/langchain-ai/langsmith-cli/commit/84ce9ad09722ac1d1ed441e46136c5293c9d3b89))
* **custom-apps:** deep-link guidance for app authors and Polly ([4fd4433](https://github.com/langchain-ai/langsmith-cli/commit/4fd4433561d248f7eef2819469b18ed5e163e7e0))
* **custom-apps:** let apps download files through the host ([bda7a7a](https://github.com/langchain-ai/langsmith-cli/commit/bda7a7a4a66fc5960f4197cb83f672fbf4f46de2))
* **custom-apps:** open external https links from custom apps ([1e5a822](https://github.com/langchain-ai/langsmith-cli/commit/1e5a8224b43adf6b6fc3230204f9238401e61607))
* **custom-apps:** return binary responses from window.langsmith.call as a Blob ([0ff3ad4](https://github.com/langchain-ai/langsmith-cli/commit/0ff3ad4c39123abadaf885ae6ca9a7c96adfd2a8))
* **run-rules:** thread-level decision-model rules ([3563aec](https://github.com/langchain-ai/langsmith-cli/commit/3563aec7b89d2be3cfad7f80f204c61a5a6694be))
* **sandboxes:** apply the sandbox delete-after-stop default to browsers ([24ac2a2](https://github.com/langchain-ai/langsmith-cli/commit/24ac2a2762c1c2ec66c9a0da3d998a1910131a61))
* search agents by normalized name or ID ([8e5d634](https://github.com/langchain-ai/langsmith-cli/commit/8e5d634b7aaa612a4d0e484737cd6d7dd1cdf64c))
* **sessions:** accept longlived_ttl_days on POST and PATCH /sessions ([44c27e3](https://github.com/langchain-ai/langsmith-cli/commit/44c27e336cde473c8c69becc157f69eb0729182d))
* **ttl:** make the allowed long-lived retention days configurable ([98e2f7a](https://github.com/langchain-ai/langsmith-cli/commit/98e2f7a3b2dae14f14f448918822f4ea3ed053a5))


### Bug Fixes

* **api:** hide the Missing sentinel from annotation queue and chart PATCH schemas ([3f3b0fe](https://github.com/langchain-ai/langsmith-cli/commit/3f3b0fe475b70c253ae3cb38f80c4fc116f7f296))
* **api:** return the canonical workspace model from GET /api/v1/settings ([a8d51ff](https://github.com/langchain-ai/langsmith-cli/commit/a8d51ffe097c166fc236e7f21f8f148ba34f6c69))
* **cli:** read project total_cost as a string or a number ([9739a8b](https://github.com/langchain-ai/langsmith-cli/commit/9739a8b2ba10be5800f442fac55e11fa06198305))
* **custom-apps:** share one window.langsmith declaration across starters ([150c1b3](https://github.com/langchain-ai/langsmith-cli/commit/150c1b3e033a19a4cb5a67e4cbda74d5db960895))
* expose session dashboards in Python and TypeScript SDKs ([63a13ab](https://github.com/langchain-ai/langsmith-cli/commit/63a13abcaa327905a74caf9d9a49883dcc22b39b))
* **sdks:** accept 204 No Content from delete endpoints ([f86eac1](https://github.com/langchain-ai/langsmith-cli/commit/f86eac15876f87f0f6b008b093dbd3099798f605))


### Performance Improvements

* **engine:** speed up historical replay prefetch ([1d43f7c](https://github.com/langchain-ai/langsmith-cli/commit/1d43f7ca4d1d206ffec56eb71d8b706ffa4b3f93))


### Documentation

* **annotation-queues:** document extend_trace_retention default on add items ([eef429e](https://github.com/langchain-ai/langsmith-cli/commit/eef429e29837830f5dbc3b477bf1a80fdbe73213))


### Build System

* **custom-apps:** upgrade starters to Macaw 1.3.5 and Tailwind 4 ([c34fb74](https://github.com/langchain-ai/langsmith-cli/commit/c34fb74720bcb503543c216a8784904eb3a1a65d))

## [0.3.13](https://github.com/langchain-ai/langsmith-cli/compare/v0.3.12...v0.3.13) (2026-10-30)


### Features

* **sandboxes:** AWS session tags on proxy role rules ([27c8d55](https://github.com/langchain-ai/langsmith-cli/commit/27c8d555942741f06852af6a61e6bc1bb4800e6b))


### Documentation

* **cli:** document calling Tool Gateway kits from custom apps ([a09decd](https://github.com/langchain-ai/langsmith-cli/commit/a09decde8c6548c3ec04b10ea3005c221aad4d25))

## [0.3.12](https://github.com/langchain-ai/langsmith-cli/compare/v0.3.11...v0.3.12) (2026-10-29)


### Features

* **cli:** add langsmith evaluators create-decision-model ([97bc90d](https://github.com/langchain-ai/langsmith-cli/commit/97bc90d0a1d5fcdf70c6634e9035272a12d75cbd))
* **cli:** hidden aliases for flag and command names agents guess ([7975835](https://github.com/langchain-ai/langsmith-cli/commit/79758358e21dfb26112844d5b0dada4d19564aa3))
* **cli:** select a project by name in generated commands ([f66d5d6](https://github.com/langchain-ai/langsmith-cli/commit/f66d5d6d3e70f08d7e97d2c3ee448983a28c1079))

## [0.3.11](https://github.com/langchain-ai/langsmith-cli/compare/v0.3.10...v0.3.11) (2026-10-29)


### Features

* **cli:** warn when `langsmith api` calls a deprecated endpoint ([b028ca7](https://github.com/langchain-ai/langsmith-cli/commit/b028ca76ea77b24b667e59d9e5065f3c554342eb))

## [0.3.10](https://github.com/langchain-ai/langsmith-cli/compare/v0.3.9...v0.3.10) (2026-10-29)


### Features

* add HTTPS destination rewrite rules for sandboxes ([d65ede1](https://github.com/langchain-ai/langsmith-cli/commit/d65ede1483711428bda44c338a84b9c3c7f5c684))

## [0.3.9](https://github.com/langchain-ai/langsmith-cli/compare/v0.3.8...v0.3.9) (2026-10-28)


### Features

* **annotation-queues:** rubric item required_if and visible_if conditions ([bffc0da](https://github.com/langchain-ai/langsmith-cli/commit/bffc0dafc90c1d50715eb76a7b271d360a1fcebd))
* **cli:** add the v2 query streaming commands ([d3359d8](https://github.com/langchain-ai/langsmith-cli/commit/d3359d8a714c1f93849112ef5b6457c543384903))
* **cli:** let profiles read the API key from an env var or command ([69fbeca](https://github.com/langchain-ai/langsmith-cli/commit/69fbeca3c195d87167a43cf848a36e9ebf4aae45))
* **cli:** point raw run queries at runs list ([e2856ba](https://github.com/langchain-ai/langsmith-cli/commit/e2856bacd9ea1a50b9f0b2ad0dc73c802642bf2a))
* **feedback:** add allows_multiple_categories flag to categorical feedback configs ([0d80907](https://github.com/langchain-ai/langsmith-cli/commit/0d80907f90d5b39533689b6b5116c86f77eebd45))
* **sandboxes:** show granular usage instead of dollar estimates ([a2318b2](https://github.com/langchain-ai/langsmith-cli/commit/a2318b2ab1281a89a8f417299f6e0ca421e4aa40))


### Bug Fixes

* **cli:** cap the v2 run query page size at 1000 ([04ef61e](https://github.com/langchain-ai/langsmith-cli/commit/04ef61edc813e3c7edd786560eb1a2338abeea4a))
* **cli:** catch the filter mistakes that make trace list fail ([382b2b3](https://github.com/langchain-ai/langsmith-cli/commit/382b2b3fd4ac376d8ea692aec8e5cbeb6e0ebf51))
* **cli:** drop --accept from every generated command ([d7dcf00](https://github.com/langchain-ai/langsmith-cli/commit/d7dcf001e654d74c156803efb342fadf186a4c59))
* **cli:** drop --accept from sessions dashboard ([4a6af0d](https://github.com/langchain-ai/langsmith-cli/commit/4a6af0d1ebf66878762d98ee8ab50f951c68cc44))
* **cli:** explain rejected credentials once instead of failing silently ([9bd3675](https://github.com/langchain-ai/langsmith-cli/commit/9bd367521bafeb98a920b138269e6f23acd5ade6))
* **cli:** tell agents how to recover from query timeouts and rate limits ([13ddf6f](https://github.com/langchain-ai/langsmith-cli/commit/13ddf6f944c6be49cdb949ce783ed5887aa275b5))


### Documentation

* **api:** describe the annotation queue, example and feedback token CLI flags ([90b3655](https://github.com/langchain-ai/langsmith-cli/commit/90b365510ed8e0600f4b1551a08930e8dc5b754f))


### Build System

* **sandboxes:** build the langsmith CLI from cli/ instead of a pinned release ([9edc33d](https://github.com/langchain-ai/langsmith-cli/commit/9edc33d7e50cd5bc4878ad4911540cd0e8f95687))

## [0.3.8](https://github.com/langchain-ai/langsmith-cli/compare/v0.3.7...v0.3.8) (2026-10-27)


### Performance Improvements

* **cli:** match the API's max page size for trace messages ([b127e53](https://github.com/langchain-ai/langsmith-cli/commit/b127e53cae967bcced3292b1b3375838b755e2cd))

## [0.3.7](https://github.com/langchain-ai/langsmith-cli/compare/v0.3.6...v0.3.7) (2026-10-27)


### Features

* **cli:** expose online-evaluators bulk-delete to the CLI ([cc038c4](https://github.com/langchain-ai/langsmith-cli/commit/cc038c4d25c2332369004ed75b3ef8501d57239a))
* **cli:** expose workspaces retrieve, update and delete to the CLI ([dfbc670](https://github.com/langchain-ai/langsmith-cli/commit/dfbc670bcacefc6b2b600a93bd48d7bb2e30e1a6))
* **cli:** mount generated operations under readable command names ([6b2ff85](https://github.com/langchain-ai/langsmith-cli/commit/6b2ff851d245676c9378b1781194b62aa10d1309))
* **sdks:** stream v2 run, trace and thread queries ([90d3920](https://github.com/langchain-ai/langsmith-cli/commit/90d3920cee0d10ef0216f35a8c7292a6776fa5e3))


### Bug Fixes

* **cli:** confirm every generated command that deletes ([dab7065](https://github.com/langchain-ai/langsmith-cli/commit/dab7065cf1334cca57275f2074c883bff7af1090))

## [0.3.6](https://github.com/langchain-ai/langsmith-cli/compare/v0.3.5...v0.3.6) (2026-10-26)


### Features

* **cli:** run the connector image from the langsmith CLI ([b9a474c](https://github.com/langchain-ai/langsmith-cli/commit/b9a474c78089e88e865c2cdfe272dd0508cb809f))
* **sandboxes:** accept proxy_config when creating a browser ([2760b75](https://github.com/langchain-ai/langsmith-cli/commit/2760b75a74cdde890444cc3d6daea6efdb4bdc8e))
* **sandboxes:** embed token-mode service URLs and browser windows with the token kept out of server-visible URLs ([5e69fde](https://github.com/langchain-ai/langsmith-cli/commit/5e69fde0f27343a524aed291c217c2bc234dc891))


### Bug Fixes

* **cli:** pick up langsmith-go v0.29.1's Windows OAuth refresh fixes ([22430ce](https://github.com/langchain-ai/langsmith-cli/commit/22430ce0258a8c69ec69bba23784b2daefcaab1e))


### Documentation

* remove the beta label from agent addressing ([0cd9984](https://github.com/langchain-ai/langsmith-cli/commit/0cd9984ba4f451cab5d2ee1a89b3b42f0e4a3295))
* **threads:** bring POST /api/v2/threads/query into API standards compliance ([b08f274](https://github.com/langchain-ai/langsmith-cli/commit/b08f274486983354cf953354c403db21e2645612))

## [0.3.5](https://github.com/langchain-ai/langsmith-cli/compare/v0.3.4...v0.3.5) (2026-10-24)


### Features

* **cli:** add tunnel connect and relay connect commands ([14f997c](https://github.com/langchain-ai/langsmith-cli/commit/14f997cf946ee9789a0b123888dbb5ed205989d3))
* **cli:** expose annotation queue operations to the CLI ([ae35f27](https://github.com/langchain-ai/langsmith-cli/commit/ae35f27afd88d76393764f6d3cedec2ba3060d96))
* **cli:** expose datasets clone to the CLI ([52517cb](https://github.com/langchain-ai/langsmith-cli/commit/52517cb347e79d76c5ae84832a591751c51823e4))
* **cli:** expose datasets share to the CLI ([e7d3416](https://github.com/langchain-ai/langsmith-cli/commit/e7d341654544693263116e5198e47dc792fd7f57))
* **cli:** expose datasets splits to the CLI ([8dcc43c](https://github.com/langchain-ai/langsmith-cli/commit/8dcc43c9105c8be39d451f642f23a3135957a13a))
* **cli:** expose datasets update to the CLI ([3657496](https://github.com/langchain-ai/langsmith-cli/commit/36574969a2c8daa8ecff136a51a66246afc755c7))
* **cli:** expose datasets update-tags to the CLI ([bedffec](https://github.com/langchain-ai/langsmith-cli/commit/bedffec0ad19c7bfa9e9a5a6a9c5bd58b4693e93))
* **cli:** expose examples operations to the CLI ([9970547](https://github.com/langchain-ai/langsmith-cli/commit/997054738185b941aee1b9ac16318e9069936a7e))
* **cli:** expose feedback operations to the CLI ([e85dcb3](https://github.com/langchain-ai/langsmith-cli/commit/e85dcb3f7162c0ec8323c1b6ff74cbb70e0bb7a4))
* **cli:** expose online evaluator operations to the CLI ([68f4eaa](https://github.com/langchain-ai/langsmith-cli/commit/68f4eaa46247da16e70ce5d6756db6fd12b41a74))
* **cli:** expose product feedback retrieval to the CLI ([363dfe5](https://github.com/langchain-ai/langsmith-cli/commit/363dfe5e2c1763f73fcb3eb025fe820dc8cdc50c))
* **cli:** expose public shared-run reads to the CLI ([2b288c6](https://github.com/langchain-ai/langsmith-cli/commit/2b288c67d61500453a850414be4bcaa738b63649))
* **cli:** expose remaining sessions operations to the CLI ([66bdefb](https://github.com/langchain-ai/langsmith-cli/commit/66bdefb78c746de094ade657da2094de88de000f))
* **cli:** expose sandbox operations to the CLI ([545270e](https://github.com/langchain-ai/langsmith-cli/commit/545270ebb7ebb30bbb88830f3a234c9a0a42defc))
* **cli:** expose sandboxes registries update and browser attachments create ([a5bdce8](https://github.com/langchain-ai/langsmith-cli/commit/a5bdce878519ecfa474d42869e3ef566b7288ccb))
* **cli:** expose server info to the CLI ([e5aac90](https://github.com/langchain-ai/langsmith-cli/commit/e5aac901eb3e37dde288baf43762efd2a12f0aa6))
* **cli:** expose workspace admin operations to the CLI ([315175a](https://github.com/langchain-ai/langsmith-cli/commit/315175aa0d9ec6dce32010b423553179ecd3f5b0))
* **cli:** expose workspace settings to the CLI ([61725e4](https://github.com/langchain-ai/langsmith-cli/commit/61725e42b71c818b2cae21dacd07a2bcc85adb92))
* **cli:** let new users sign up from the CLI ([1dc89dd](https://github.com/langchain-ai/langsmith-cli/commit/1dc89dde8d624a7aea42a4dce5d94eb42b351ddc))
* **cli:** make --project optional for traces get on v1 deployments ([83ebfd9](https://github.com/langchain-ai/langsmith-cli/commit/83ebfd90cf3c2b610d8a3053f7445686549e605b))
* identify CLI requests with version, command and agent headers ([a1710d4](https://github.com/langchain-ai/langsmith-cli/commit/a1710d4e3702c18a5261eb3364fbc8c0bb89d6da))
* identify CLI requests with version, command and agent headers ([913b8c6](https://github.com/langchain-ai/langsmith-cli/commit/913b8c6813d7f18f51c35ef10d899a27c0ef9590))
* let Engine boards verify without requesting a preview ([adb8711](https://github.com/langchain-ai/langsmith-cli/commit/adb87116839b40aaeb55546b4e39748fb87aea8f))
* merge generated commands into hand-written ones and nest subresources (CLI-51) ([c5c083a](https://github.com/langchain-ai/langsmith-cli/commit/c5c083a4a83b82ee2f6d665bc52f2b7280e2acd5))
* rename CLI feedback to langsmith report (CLI-52) ([f7fa10c](https://github.com/langchain-ai/langsmith-cli/commit/f7fa10c0003f19baf948a382b109498130e94e90))
* rename CLI feedback to langsmith report (CLI-52) ([3c0cd2b](https://github.com/langchain-ai/langsmith-cli/commit/3c0cd2b53573181f11c3dd8240b364725b1161c9))


### Bug Fixes

* **examples:** keep sending outputs until servers accept reference_outputs ([26d9989](https://github.com/langchain-ai/langsmith-cli/commit/26d9989c9c7d84aa3a1d41cc6ab330a360f25329))
* make generated mounting order-independent and stricter (CLI-51) ([a030469](https://github.com/langchain-ai/langsmith-cli/commit/a0304694badb901a3329ff14897e03e860d78282))
* panic on nesting under a generated command, check op aliases (CLI-51) ([2f564d1](https://github.com/langchain-ai/langsmith-cli/commit/2f564d1b68193fce2edfeb31aefb4c19aa9370f0))
* **sandbox:** use ProxyConfigParam for --proxy-config ([157bd91](https://github.com/langchain-ai/langsmith-cli/commit/157bd911b24d63c7856c7e13bfc7e9708266eebf))


### Chores

* **deps:** bump actions/create-github-app-token from 3.2.0 to 3.3.0 ([22845fd](https://github.com/langchain-ai/langsmith-cli/commit/22845fda9e07feb32af06da36d2f27771f9b7012))
* **deps:** bump actions/create-github-app-token from 3.2.0 to 3.3.0 ([62d3df5](https://github.com/langchain-ai/langsmith-cli/commit/62d3df56241ce2b679a4bd7981ca751085f41975))
* **deps:** bump github.com/tidwall/gjson from 1.19.0 to 1.20.0 ([6103695](https://github.com/langchain-ai/langsmith-cli/commit/6103695b3abb6ce7dd5b77e71569a35728165217))
* **deps:** bump github.com/tidwall/gjson from 1.19.0 to 1.20.0 ([7d690f3](https://github.com/langchain-ai/langsmith-cli/commit/7d690f39f62073f9e83adf9bc7f83dcc7388bdf7))
* **deps:** bump github.com/tidwall/pretty from 1.2.1 to 1.2.2 ([ef5949a](https://github.com/langchain-ai/langsmith-cli/commit/ef5949a0876ca7abec69aef9932622baee60468b))
* **deps:** bump github.com/tidwall/pretty from 1.2.1 to 1.2.2 ([9a5a94b](https://github.com/langchain-ai/langsmith-cli/commit/9a5a94b1c1556a16a0ff03868628935ca03dbc6e))
* **deps:** bump goreleaser/goreleaser-action from 7.2.3 to 7.3.0 ([63fe63d](https://github.com/langchain-ai/langsmith-cli/commit/63fe63d11ccdd1c796b4e8cd81a01cd6486e0734))
* **deps:** bump goreleaser/goreleaser-action from 7.2.3 to 7.3.0 ([c74d599](https://github.com/langchain-ai/langsmith-cli/commit/c74d59974128fc7ac55e119845a800e638a89b73))
* sync generated commands ([a065b3b](https://github.com/langchain-ai/langsmith-cli/commit/a065b3b06200720a6a076e0f45696bc51417aec7))
* sync generated commands ([2ed5174](https://github.com/langchain-ai/langsmith-cli/commit/2ed51744716244b5323f1db2c61a7f1cc736023e))
* sync generated commands ([6829c3b](https://github.com/langchain-ai/langsmith-cli/commit/6829c3b024aaebb29b0ae52b17dea57245df5468))
* sync generated commands ([bc04a47](https://github.com/langchain-ai/langsmith-cli/commit/bc04a478381dcf9fd604eaa4acfcd60245925547))
* sync generated commands ([8b422fc](https://github.com/langchain-ai/langsmith-cli/commit/8b422fc9e4e007707111c256a44efa98b598e05f))
* sync generated commands ([a8e99bb](https://github.com/langchain-ai/langsmith-cli/commit/a8e99bb3d9636c4255d569250bd88c49ee63a026))
* sync generated commands ([ab9e526](https://github.com/langchain-ai/langsmith-cli/commit/ab9e52635ff8323cd29e74aec816d6fa8992152f))
* sync generated commands ([7553c21](https://github.com/langchain-ai/langsmith-cli/commit/7553c21e021e0174b65e09f771daa5e9539e985e))
* sync generated commands ([b53cea9](https://github.com/langchain-ai/langsmith-cli/commit/b53cea9ab933c5461354007f0e044a58ec3e0243))
* sync generated commands ([a154150](https://github.com/langchain-ai/langsmith-cli/commit/a15415009ad0c2447672a0feaf89c91fb74ea71e))
* sync generated commands ([8095965](https://github.com/langchain-ai/langsmith-cli/commit/80959653985ddcbcf3a6a812a4c9dd960899a95b))
* sync generated commands ([023855e](https://github.com/langchain-ai/langsmith-cli/commit/023855ef6372acec3481274807c17471b7afeda0))
* sync generated commands ([406f932](https://github.com/langchain-ai/langsmith-cli/commit/406f932eb39bf9725d5b8bb13df2bdffbf7736fb))
* sync generated commands ([6dc7784](https://github.com/langchain-ai/langsmith-cli/commit/6dc7784f7eba2f65924524e510c9ac2929d8031a))
* sync generated commands ([c312b37](https://github.com/langchain-ai/langsmith-cli/commit/c312b37c1f12cb70f191fb9433e2af07033370f5))


### Refactors

* **trace:** set the trace feedback window through typed SDK fields ([b1efca4](https://github.com/langchain-ai/langsmith-cli/commit/b1efca468bb950025275bd90990cb4dad7693035))
* **trace:** set the trace feedback window through typed SDK fields ([f1c4f02](https://github.com/langchain-ai/langsmith-cli/commit/f1c4f02736f3fa1623f8fc42a1504039ab4f0ea4))
