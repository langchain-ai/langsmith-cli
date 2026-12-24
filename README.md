# langsmith-cli

An agent-first CLI for querying and managing [LangSmith](https://smith.langchain.com) resources.

Built for AI coding agents (deepagents, Claude Code, Cursor, etc.) and developers who need fast, scriptable access to projects, traces, runs, datasets, evaluators, experiments, and threads.

## Installation

### Install script (recommended)

macOS / Linux:

```bash
curl -fsSL https://cli.langsmith.com/install.sh | sh
```

Windows (PowerShell):

```powershell
irm https://cli.langsmith.com/install.ps1 | iex
```

### Homebrew

```bash
brew install langchain-ai/tap/langsmith-cli
```

### Scoop

```powershell
scoop install langsmith-cli
```

### PyPI

The CLI is published to PyPI as [`langchain-langsmith-cli`](https://pypi.org/project/langchain-langsmith-cli/), with a wheel per platform that contains the same binary as the other install methods. No Python code runs when you use it.

```bash
# As a standalone tool (recommended)
uv tool install langchain-langsmith-cli
pipx install langchain-langsmith-cli

# Into the current environment
pip install langchain-langsmith-cli
```

Any PyPI proxy works, such as a JFrog Artifactory PyPI remote repository or a Nexus PyPI proxy, so you can install it where only an internal package index is reachable.

> [!WARNING]
> `pip install langsmith-cli` installs a different, third-party package. The LangSmith CLI's package is `langchain-langsmith-cli`.

### GitHub releases

Download the latest binary for your platform from [GitHub Releases](https://github.com/langchain-ai/langsmith-cli/releases).

### Upgrade

```bash
langsmith self-update
```

This updates install script and GitHub Releases installs in place. For an install from a package manager, it prints the command to run instead:

| Installed with | Update with |
| --- | --- |
| Homebrew | `brew upgrade langchain-ai/tap/langsmith-cli` |
| Scoop | `scoop update langsmith-cli` |
| `uv tool install` | `uv tool upgrade langchain-langsmith-cli` |
| pipx | `pipx upgrade langchain-langsmith-cli` |
| pip | `python -m pip install --upgrade langchain-langsmith-cli`, using the Python of the environment it's installed in |

See [`self-update`](#self-update--update-langsmith-to-the-latest-version) for the full list.

## Authentication

Set your API key as an environment variable:

```bash
export LANGSMITH_API_KEY="lsv2_pt_..."
```

Optionally set defaults:

```bash
export LANGSMITH_ENDPOINT="https://api.smith.langchain.com"  # For self-hosted
export LANGSMITH_WORKSPACE_ID="<workspace-id>"                # Default workspace
export LANGSMITH_PROJECT="my-default-project"                 # Default project for queries
```

Agent skills that run `langsmith` pass `--skill <skill-name>` on those commands
(or set `LANGSMITH_SKILL`; the flag wins). The CLI sends it in the
`X-LangSmith-CLI-Skill` header, alongside the command name and calling agent, so
LangSmith can count CLI usage by skill.

Or save the credentials in a profile:

```bash
langsmith auth login                    # OAuth
langsmith auth signup                   # Create an account in the browser, then log in to it
langsmith profiles create prod           # API key, taken from $LANGSMITH_API_KEY
```

Profiles live in `~/.langsmith/config.json`, written owner-only; the CLI warns
if it is readable by other users.

To keep an API key out of that file, save where it lives instead. The variable
is read, or the command run, each time the profile is used:

```bash
langsmith profiles create prod --api-key-env PROD_LANGSMITH_API_KEY
langsmith profiles create prod --api-key-cmd 'op read "op://Private/LangSmith/credential"'
```

Or save the key in the OS keychain (macOS Keychain, Windows Credential Manager,
or the Linux Secret Service). `LANGSMITH_SECRET_STORE=keychain` does this for
every profile and moves keys already in the file the next time the CLI saves
the config, for example on `langsmith profiles use <name>`. Without a keychain,
the key stays in the file with a warning. `auth login` does not use the
keychain yet and refuses a keychain profile. The Go SDK reads keychain
profiles; the Python, JavaScript, and Java SDKs do not yet.

```bash
langsmith profiles create prod --keychain
```

`langsmith auth info` shows where the active profile's key comes from.

Other settings can be passed as flags:

```bash
langsmith --workspace <workspace-id> trace list --project my-app
```

### Generate a self-hosted recovery password hash

Generate a hash for `RECOVERY_ADMIN_PASSWORD_HASH` entirely offline, without logging in or setting an API key:

```bash
langsmith auth hash-password --format pretty
```

The command prompts for a password and confirmation without echoing either. It prints a PBKDF2-SHA256 hash with 600,000 iterations and a fresh 16-byte salt. Store the hash through your deployment's secret wiring; keep the strong, unique original password separately for recovery login. Generating a hash does not configure the server or change an account.

For automation, pipe the password from a secret manager using `--password-stdin` (at most 4096 bytes, with one trailing LF or CRLF removed). Do not pass passwords as command arguments. Use `--format json` for a JSON string instead of the bare hash.

## LLM Gateway

The `gateway` commands (experimental) call the LangSmith LLM Gateway with the
same credentials as every other command: your `langsmith auth login` OAuth
login, or an API key. The gateway URL comes from the API URL
(`gateway.smith.langchain.com` for `api.smith.langchain.com`, `<origin>/gateway`
for self-hosted); override it with `--gateway-url` or `LANGSMITH_GATEWAY_URL`.

List the models the gateway serves your workspace, after its model access
policies. A `<provider>/<model>` ID routes to that provider; an ID without a
provider prefix is a LangChain-hosted model.

```bash
langsmith gateway models
langsmith gateway models --provider anthropic
langsmith gateway models --jq '.[].id'
```

Run any command with its Anthropic and OpenAI API requests sent through the
gateway. `gateway wrap` starts a proxy on `127.0.0.1` that attaches your
credentials to each request, refreshing an OAuth access token as it expires,
and points `ANTHROPIC_BASE_URL`/`ANTHROPIC_AUTH_TOKEN` and
`OPENAI_BASE_URL`/`OPENAI_API_KEY` at it, with an `sk-` key for that run
only, which works only against the proxy. Other provider keys and settings are
removed from the command's environment.

Flags for `langsmith` go before the command; everything from the command on is
passed to it.

```bash
langsmith gateway wrap claude                         # Claude Code, interactive
langsmith gateway wrap claude -p "summarize this"     # arguments go to Claude Code
langsmith --profile eu gateway wrap codex             # another logged-in profile
langsmith gateway wrap python agent.py
```

## Tool Gateway

The `tools` commands (experimental) list and call the MCP tools your workspace
has in LangSmith Tool Gateway: built-in integrations such as Linear, Slack and
GitHub, and the MCP servers your workspace added. They need no MCP client and no
per-server setup. LangSmith stores each server's credentials and applies your
workspace's policies, and calls run as you, so log in with
`langsmith auth login` or use a personal API key.

```bash
langsmith tools list                       # servers you can use, and which are connected
langsmith tools list linear                # one server's tools and their arguments
langsmith tools list linear.create_issue   # one tool in full
langsmith tools search "create a calendar event"   # find a tool by task
langsmith tools connect linear             # connect your account in the browser
```

Call a tool with `name=value` arguments. Each value is read as the type the
tool's schema gives it, so objects and arrays are JSON; repeat a name to build an
array, and use `name=@file` to read a value from a file. `--args` takes every
argument as one JSON object, `@file`, or `-` for stdin.

```bash
langsmith tools call linear.list_issues assignee=me limit=5
langsmith tools call linear.create_comment issueId=LS-1 body=@comment.md
langsmith tools call linear.list_issues --args '{"assignee": "me"}' --data --jq keys
```

The result's text goes to stdout; `--format json` prints the whole MCP result, and
`--data` only what it holds: its structured content, or its text parsed as JSON.
`--save-images <dir>` writes returned images to files.
The command exits non-zero when the tool reports an error, and prints a link when
you still need to connect your account. A server is named by the Server column of
`tools list`, or by its name or ID.

If a policy requires approval, `tools call` asks you in the terminal. For a server
that can't carry the question, use the tool's name from `tools search`.

## Quick Start

```bash
# Give your coding agents (Claude Code, Cursor, Codex) the LangSmith skills and MCP server
langsmith setup

# List tracing projects
langsmith projects list

# List recent traces in a project
langsmith traces list --project my-app --limit 5

# Get a specific trace with full detail
langsmith traces get <trace-id> --full

# List LLM calls with token counts
langsmith runs list --project my-app --run-type llm --include-metadata

# List datasets
langsmith datasets list

# List experiments for a dataset
langsmith experiments list --dataset my-eval-set

# Find what broke, replay it against your fix, then check the fix worked
langsmith investigate --project my-app
langsmith replay --project my-app --finding 1 -- python replay.py
langsmith verify --project my-app --since 2026-11-30T14:00:00Z

# Turn failing runs into examples, rerun, and compare
langsmith examples create --dataset regressions --from-run <run-id>
langsmith experiments run --dataset regressions --name candidate -- python app.py
langsmith experiments compare baseline candidate
```

## For coding agents

[docs/agent-reference.md](https://github.com/langchain-ai/langsmith-go/blob/main/cli/docs/agent-reference.md) is a task-oriented reference for coding agents (Claude Code, Codex, Cursor and others): which commands to use for traces, datasets, experiments, prompts, evaluators, feedback and annotation queues, with key flags, JSON output, paging and safety notes. It is generated from the command tree, so it matches this version of the CLI. `langsmith docs agents` prints the same reference for the installed binary, `langsmith docs agents --index` prints only the basics and a list of topics, and `langsmith docs agents <topic>` prints one section.

## Product feedback

Submit feedback about the CLI directly from the terminal:

```bash
langsmith report "Trace output is hard to scan"
langsmith report --category bug "The command fails on Windows"
```

`--category` accepts `bug`, `feature-request`, `usability` (the default),
`documentation`, or `other`. The feedback payload contains the note, category,
CLI version, operating system, architecture, and a fixed CLI source value. It
does not collect command arguments, output, environment variables, file paths,
traces, prompts, or other local context. Authentication, routing, idempotency,
and standard client headers accompany the request. The collector is available
on LangSmith Cloud and BYOC, not standalone self-hosted deployments.

## Output Formats

Commands print human-readable tables and trees by default. From 1.0.0, output that is piped or redirected defaults to JSON; until then such output stays pretty and the CLI warns on stderr. Pass `--format` to choose explicitly. Every command also takes `--json`, which is the same as `--format json`; combining it with a different `--format` is an error.

Stdout carries only the result. Notes about it go to stderr, once per command: the profile and workspace used when more than one profile is saved, a list that stopped at `--limit` while more items match, and a run or trace list that only searched the default 7-day window. With `--format json` or `--jq` each note is one JSON object per line with a `notice` field (`active_profile`, `truncated`, `default_time_window`).

```bash
langsmith traces list --project my-app
```

```bash
langsmith --format=json trace list --project my-app
```

```bash
langsmith trace list --project my-app --json
```

```bash
langsmith traces list --project my-app -o traces.json
```

Every command that prints JSON takes `--jq` to filter it with a jq expression, so you don't need `jq` installed. `--jq` implies `--format=json`; strings, numbers and booleans print bare, objects and arrays as compact JSON. An invalid expression fails before the command does anything. Files written with `-o` keep the full output.

```bash
langsmith traces list --project my-app --jq '.[].trace_id'
langsmith agents list --jq 'map(select(.name == "support")) | .[0].id'
```

## Exit codes

Every failure exits 1 until 1.0.0, which switches every command, including the ones generated from the API, to the detailed codes below so a script or agent can tell a retryable failure from one it has to fix. Set `LANGSMITH_EXIT_CODES=detailed` to use them now. Until then, a failure whose code will change writes a deprecation warning to stderr naming the new code (a JSON object with `"deprecated": true` and `"kind": "exit_code"` under `--format json` or `--jq`). The error message goes to stderr.

| Code | Meaning | What to do |
| --- | --- | --- |
| 0 | Success | |
| 1 | Bad input: invalid flags or arguments, a request the API rejected as invalid (400, 422), or any failure not listed below | Fix the input before retrying; for a failure not listed below, read the error message |
| 2 | Authentication: no credentials, or the API rejected them (401, 403) | Check the API key, its workspace and region, or run `langsmith auth login` |
| 3 | Not found (404, 410), including a `--project` name that matches no project | Check the ID or name |
| 4 | Conflict or limit: the request is valid but the resource's state or the plan refuses it (409, 402) | Don't retry unchanged |
| 5 | A `--wait` timed out before the operation finished | The operation may still finish; check its status with the ID in the output or error instead of starting it again |
| 6 | Server error (5xx), a request timeout (408), or the API could not be reached | Retry reads with backoff. For writes, check whether the change took effect before repeating it |
| 7 | Rate limited (429) | Retry with backoff |

`langsmith sandboxes exec` is the exception: it exits with the remote command's own exit code. Scripts that only check for a non-zero exit are unaffected by the switch.

## Selecting a project

Every command that operates on a project takes either `--project <name>` or
`--project-id <session UUID>`, and `$LANGSMITH_PROJECT` supplies the name when
neither is set. The two flags are mutually exclusive.

```bash
langsmith traces list --project 'my-app'
langsmith traces list --project-id 519bb9dd-079b-4488-8610-e330951ea3e4
```

Prefer `--project-id` when a program is building the command line. Project names
are free-form — users can create one containing spaces, quotes, or shell
metacharacters — so a name has to be quoted correctly at every call site, and a
name that is quoted wrongly matches nothing and returns an empty result rather
than an error. A UUID needs no quoting. `--project-id` also skips the name
lookup, saving a round-trip.

`langsmith projects list` returns the `id` to use.

## Command Reference

### `project` — List and delete tracing projects

A tracing project (session) is a namespace that groups related traces together. This lists only tracing projects, not experiments — use `experiment list` for those.

Results are **paginated** — by default, only the first **20** projects are returned (use `--limit` to change). Projects are sorted by **most recent activity** (`last_run_start_time`, descending).

```bash
# List tracing projects (default: 20 results, most recently active first)
langsmith projects list
langsmith projects list --limit 50

# Filter by name
langsmith projects list --name-contains chatbot

# Machine-readable JSON
langsmith --format=json project list

# Permanently delete a project and all of its traces (requires confirmation)
langsmith projects delete --project-id 519bb9dd-079b-4488-8610-e330951ea3e4
```

`projects delete` prints `"status": "deleting"` while the project and its traces are removed in the background. From 1.0.0 it removes the project before returning and prints `"status": "deleted"`; treat both values as success.

### `trace` — Query and export traces

A trace is a tree of runs representing one end-to-end invocation of your application.

Results are **paginated** — by default, only the first **20** traces are returned (use `--limit` to change). Traces are sorted **newest-first** by start time. By default, only traces from the **last 7 days** are returned; use `--since` or `--last-n-minutes` to change the time window. To page deterministically, pass `--cursor ""` on the first call: the JSON output becomes `{"traces": [...], "cursors": {"next": "..."}}`, and passing `cursors.next` back as `--cursor` resumes right after the last item. `cursors.next` is absent on the last page.

```bash
# List recent traces (default: 20 results, newest first)
langsmith traces list --project my-app
langsmith traces list --project my-app --limit 50 --last-n-minutes 60

# Filter traces
langsmith traces list --project my-app --error           # Only errors
langsmith traces list --project my-app --min-latency 5   # Slow traces (>5s)
langsmith traces list --project my-app --tags production  # By tag
langsmith traces list --project my-app --name "agent"     # By name

# Include additional fields
langsmith traces list --project my-app --include-metadata   # + status, duration, tokens, costs
langsmith traces list --project my-app --include-io         # + inputs, outputs, error
langsmith traces list --project my-app --include-feedback   # + feedback_stats
langsmith traces list --project my-app --full               # All fields (metadata + io + feedback)

# Show trace hierarchy (fetches full run tree for each trace)
langsmith traces list --project my-app --show-hierarchy --limit 3

# Get a specific trace
langsmith traces get <trace-id> --full

# Export traces to JSONL files (one per trace)
langsmith traces export ./traces --project my-app --limit 20 --full

# Custom filename pattern (supports {trace_id} and {name} placeholders)
langsmith traces export ./traces --project my-app --filename-pattern "{name}_{trace_id}.jsonl"
```

### `run` — Query individual runs

A run is a single step within a trace (LLM call, tool call, chain step, etc.).

Results are **paginated** — by default, only the first **50** runs are returned (use `--limit` to change). Runs are sorted **newest-first** by start time. By default, only runs from the **last 7 days** are returned; use `--since` or `--last-n-minutes` to change the time window. To page deterministically, pass `--cursor ""` on the first call: the JSON output becomes `{"runs": [...], "cursors": {"next": "..."}}`, and passing `cursors.next` back as `--cursor` resumes right after the last item. `cursors.next` is absent on the last page.

```bash
# List LLM calls (default: 50 results, oldest first)
langsmith runs list --project my-app --run-type llm
langsmith runs list --project my-app --run-type tool --name search

# --name is an exact match; use --filter for a substring match
langsmith runs list --project my-app --filter 'like(name, "%search%")'

# Find expensive calls
langsmith runs list --project my-app --run-type llm --min-tokens 1000 --include-metadata

# Include feedback scores
langsmith runs list --project my-app --include-feedback

# Get a specific run
langsmith runs get <run-id> --full

# Export to JSONL (default limit: 100)
langsmith runs export llm_calls.jsonl --project my-app --run-type llm --full
```

> **Query backend:** the CLI selects the runs query API automatically from the deployment reported by `/info` — LangSmith Cloud and self-hosted `>= 0.16` use the v2 (SmithDB) API; older self-hosted uses v1. No flag is needed. On v2, `trace list` and `trace export` select traces through `/v2/traces/query`, and `trace get`, `trace export` and `--show-hierarchy` read each trace through `/v2/traces/{trace_id}/runs`, which requires a project. `trace get` can omit `--project` / `--project-id` on both: it looks the trace's root run up by ID across the current workspace's projects and experiments that were active or created in the lookup window (last 7 days unless `--since` or `--last-n-minutes` is set; up to 1,000 of each, skipping projects whose runs you can't read), then reads the trace. Self-hosted `< 0.18.23` does that lookup through the v1 runs query. If the trace isn't found, pass the project. A few v2-only features (`trace messages`, `thread messages`) are unavailable on self-hosted `< 0.16`.

### `investigate`, `replay` and `verify` — Diagnose failures and check fixes

Workflow commands run a fixed set of reads and return one compact report, so an agent makes one call instead of chaining `traces stats`, `runs list` and `projects issues list` itself. Pass `--format json` for the machine-readable report; every suggested follow-up command is in `.next`.

`investigate` compares the window (default: last 24h) with a baseline just before it (`--baseline`, default `7d`): root-trace count, error rate, p50/p99 latency and cost; the newest failed runs (`--sample`, default 200) grouped by step and normalized error, each with a likely cause, trace count, first-seen time, NEW or ongoing status, and evidence trace IDs; and open Issues Board issues that mention a finding. LangGraph interrupts are excluded.

`verify` checks that failures stopped after a fix. `--since` is when the fix went live; failures in the window before it (`--baseline`, default `24h`) are the targets, narrowed with `--match`. Each target is `still_failing` if the error recurred, `fixed` if it did not and at least `--min-expected` (default 3) failures were expected at the baseline rate, `inconclusive` if there were too few runs to tell, or `no_traffic`. Errors that appear only after the fix are listed as `new_failures`.

`replay` checks a fix before it ships. It takes the evidence traces of the window's findings (numbered as in `investigate` for the same window; `--finding` picks one) or `--trace-ids`, and runs the command after `--` once per trace, directly rather than through a shell, with the trace's root inputs as JSON on stdin and `LANGSMITH_REPLAY=1` and `LANGSMITH_REPLAY_TRACE_ID` in its environment. Exit 0 is `fixed` when the trace's root failed in production (`passes` when only a child run failed and the app recovered); a non-zero exit is `still_failing` when its last output line has the production failure's exception type or likely cause, and `fails_differently` otherwise. The verdict is `fixed`, `partially_fixed`, `not_fixed` or `not_run`; `--fail-on partially_fixed` (or `not_fixed`) exits 1 when it is that bad or worse, for CI. Replays run your app for real, so check the cases with `--dry-run` first; replayed runs are traced only to `--trace-project` (tracing is turned off for the command otherwise, so an exported `LANGSMITH_PROJECT` never receives them). `--trace-ids` can be from any time.

```bash
langsmith investigate --project my-app
langsmith investigate --project my-app --last-n-minutes 60 --baseline 24h --format json

langsmith replay --project my-app --finding 1 --dry-run
langsmith replay --project my-app --finding 1 -- python replay.py

langsmith verify --project my-app --since 2026-11-10T14:00:00Z --match RateLimitError
```

### `thread` — Query conversation threads

A thread groups multiple root runs sharing a thread_id (multi-turn conversations).

Results are **paginated** — by default, only the first **20** threads are returned (use `--limit` to change). Threads are sorted by **most recent activity** (newest first).

```bash
# List threads (default: 20 results, newest first; requires --project)
langsmith threads list --project my-chatbot
langsmith threads list --project my-chatbot --last-n-minutes 120

# Get all turns in a thread
langsmith threads get <thread-id> --project my-chatbot --full
```

### `streaming` — Search runs, threads and traces with AI search

`--ai-search` takes a natural-language query and only works on the streaming
commands. Each SSE event prints as a JSON patch, and `--max-items` counts
events. These commands take `--project-id` only.

```bash
langsmith threads streaming query --project-id <project-id> --ai-search "user asks for a refund"
langsmith traces streaming query --project-id <project-id> --ai-search "tool call failed"
langsmith runs streaming query-v2 --project-id <project-id> --ai-search "slow LLM calls" --max-items 20
```

### Stream a SQL query

Use `langsmith sql query --stream` in a SQL-enabled workspace to print one JSON
Patch batch per line as it arrives. The batches describe columns, rows, and final
query metadata. The command exits nonzero if the stream fails, even after printing
rows. Omit `--stream` to print a single complete result. Select a project by
name with `--project`, or repeat `--project-id` to query multiple projects.

```bash
langsmith sql query --stream --project-id "$PROJECT_ID" --query "SELECT name FROM runs WHERE start_time > now() - INTERVAL '1 hour' LIMIT 10"
```

### `insights` — Create and query insight reports

Insight reports analyze traces in a project to identify usage patterns, common
behaviors, and failure modes. Creating a report is asynchronous and may incur
model costs. Define the report with a manual-mode JSON configuration:

```json
{
  "name": "Weekly reliability review",
  "summary_prompt": "Identify the request and outcome: {{run.inputs}} {{run.outputs}}",
  "last_n_hours": 168,
  "filter": "eq(is_root, true)",
  "model": "openai",
  "schedule_cron": "0 9 * * 1"
}
```

Create the report asynchronously, or wait for it to finish. If
`schedule_cron` is present, the configuration also starts future jobs on that
schedule; the initial job still starts immediately:

```bash
langsmith insights create --project my-app --config insights.json
langsmith insights create --project my-app --config insights.json --wait

# List, update, or delete saved job configurations
langsmith insights config list --project my-app
langsmith insights config update <config-id> --project my-app --config insights.json
langsmith insights config delete <config-id> --project my-app --yes

# Run an existing configuration now, without changing its schedule
langsmith insights run <config-id> --project my-app

# List reports and fetch a completed result
langsmith insights list --project my-app
langsmith insights get <insight-id> --project my-app
```

The summary prompt is a Mustache template and must reference at least one of
`{{run.inputs}}`, `{{run.outputs}}`, `{{run.error}}`, `{{run.feedback}}`, or
`{{all_thread_messages}}`. Auto mode and `user_context` are not supported;
express the report's intent directly in `summary_prompt`. Use `--config -` to
read the JSON from stdin. The configuration also supports `start_time`,
`end_time`, `sample`, `hierarchy`, `partitions`, `attribute_schemas`,
`cluster_model`, `summary_model`, `description`, and `schedule_cron`. Set
`cluster_model` and `summary_model` together to `openai`, `anthropic`, or
workspace model-configuration UUIDs; model display names are not accepted.
When updating, the file replaces the saved name and analysis configuration.
Omit `description` or `schedule_cron` to preserve its current value; use an empty
description to clear its contents or set `schedule_cron` to `null` to disable
the schedule.

### `dataset` — Manage evaluation datasets

List results are **paginated** — by default, only the first **100** datasets are returned (use `--limit` to change).

```bash
# List datasets (default: 100 results)
langsmith datasets list
langsmith datasets list --name-contains eval

# Get dataset details
langsmith datasets get my-dataset

# Create and delete
langsmith datasets create --name my-eval-set --description "QA pairs for v2"
langsmith datasets create --name my-eval-set --if-not-exists  # returns it if it exists
langsmith datasets delete my-old-dataset --yes

# Export examples to JSON
langsmith datasets export my-dataset ./data.json --limit 500

# Upload from JSON file
langsmith datasets upload data.json --name new-dataset
```

### `example` — Manage dataset examples

List results are **paginated** — by default, only the first **20** examples are returned (use `--limit` to change). Use `--offset` to paginate through results.

```bash
# List examples (default: 20 results)
langsmith examples list --dataset my-dataset
langsmith examples list --dataset my-dataset --split test --limit 50

# Paginate through examples
langsmith examples list --dataset my-dataset --limit 20 --offset 20

# Create an example
langsmith examples create --dataset my-dataset \
  --inputs '{"question": "What is LangSmith?"}' \
  --outputs '{"answer": "A platform for LLM observability"}'

# Create with metadata and split assignment
langsmith examples create --dataset my-dataset \
  --inputs '{"question": "What is tracing?"}' \
  --outputs '{"answer": "Recording LLM application execution"}' \
  --metadata '{"source": "manual", "version": 2}' \
  --split test

# Turn runs into examples. Each example copies the run's inputs, outputs and
# attachments and keeps the run as its source. --from-run is repeatable, and
# --from-run - reads run IDs from stdin. --skip-duplicates skips runs whose
# inputs already match an example in the dataset.
langsmith examples create --dataset regressions --from-run <run-id> --skip-duplicates
langsmith runs list --project my-app --error --jq '.[].run_id' \
  | langsmith examples create --dataset regressions --from-run - --skip-duplicates

# Delete an example
langsmith examples delete <example-id> --yes
```

### `evaluator` — Manage evaluators and their rules

An **evaluator** is the shared scorer shown on the Evaluators page. A **rule** attaches an evaluator to one project or dataset with its own sampling rate and filters. A rule's name can differ from its evaluator's name, so rule output shows both `rule_name` and `evaluator_name`.

```bash
# Evaluators: list, get by name (as shown in the UI) or ID, delete by ID
langsmith evaluator list
langsmith evaluator get ready_for_task_grade
langsmith evaluator delete <evaluator-id> --delete-rules --yes

# Rules: list (optionally per project, dataset, or evaluator), get, delete one
langsmith evaluator rule list --project my-app
langsmith evaluator rule list --evaluator-id <evaluator-id>
langsmith evaluator rule get <rule-id>
langsmith evaluator rule delete accuracy --dataset my-eval-set --yes

# Upload an offline evaluator (for experiments). The file is sent unchanged, so
# imports and helpers are kept; it must define perform_eval (Python) or
# performEval (JavaScript/TypeScript) itself.
langsmith evaluator upload evals.py --name accuracy --dataset my-eval-set

# Upload an online evaluator (for production monitoring)
langsmith evaluator upload evals.py --name latency-check --project my-app

# Set sampling rate (evaluate a fraction of runs, 0.0-1.0)
langsmith evaluator upload evals.py --name latency-check --project my-app --sampling-rate 0.5

# Upload an advanced evaluator, which runs in a sandbox, defines evaluate(ctx), and can install
# dependencies (requirements.txt or package.json, sent as is) and use workspace
# secrets. The command waits for the build and exits non-zero if it fails;
# --no-wait returns right away. Uploads that contain what looks like a hardcoded
# credential are refused unless you pass --ignore-credential-check, and advanced
# evaluators that import modules from their own folder are refused unless you
# pass --ignore-import-check.
langsmith evaluator upload evals.py --name accuracy --dataset my-eval-set \
  --advanced --dependencies requirements.txt --workspace-secret OPENAI_API_KEY

# Score whole threads or trajectories (advanced only): --input thread,
# all_messages, human_ai_pairs, first_human_last_ai, or trajectory
langsmith evaluator upload thread_eval.py --name resolution --project my-app \
  --advanced --input thread

# Replace an existing evaluator's code. The evaluator stays an advanced evaluator
# or not, unless you pass --advanced. The rule keeps its sampling rate, filters,
# webhooks, and other actions unless you pass --sampling-rate or --trace-filter.
langsmith evaluator upload evals.py --name accuracy --dataset my-eval-set --replace --yes

# --function is deprecated and is removed in 1.0.0. It uploads one function,
# renamed to perform_eval/performEval, without the rest of the file, and cannot
# be combined with --advanced, --dependencies, --workspace-secret, --input, or --no-wait.

# Create an LLM-as-judge evaluator (--model-config is always required)
# model.json: copy the structured.model block from an existing evaluator or the UI.
langsmith evaluator create-llm \
  --name relevance --project my-app \
  --prompt prompt.json --schema schema.json --model-config model.json \
  --variable-mapping '{"input":"input.question","output":"output.answer"}'

# Or reference an existing Prompt Hub commit (--hub-ref replaces --prompt and --schema)
langsmith evaluator create-llm \
  --name relevance --project my-app \
  --hub-ref my-org/relevance:latest --model-config model.json
```

### `experiment` — Run experiments and query their results

List results are **paginated** — by default, only the first **20** experiments are returned (use `--limit` to change).

```bash
# List experiments (default: 20 results)
langsmith experiments list
langsmith experiments list --dataset my-eval-set

# Get experiment results (feedback stats, run stats)
langsmith experiments get my-experiment-2024-01-15

# Run your app over a dataset and record an experiment. The command after --
# reads each example's inputs as JSON on stdin and prints outputs as JSON.
langsmith experiments run --dataset my-eval-set --name baseline -- python app.py
langsmith experiments run --dataset my-eval-set --name candidate --concurrency 8 -- python app.py

# Compare a candidate with a baseline on the same dataset: each feedback score,
# cost, latency p50/p99, tokens and error rate, and the examples that got worse
langsmith experiments compare baseline candidate
```

`experiments run` runs the command once per example, outside a shell, with the example's inputs on stdin and `LANGSMITH_EXAMPLE_ID` and `LANGSMITH_RUN_ID` in its environment. The dataset's evaluators score the runs asynchronously, so check scores later with `experiments get`. It exits non-zero only when the experiment itself can't be created, recorded or closed; examples whose command failed are counted in `error_count`.

`experiments compare` treats higher scores as better and lists regressed examples as `pass_to_fail`, `score_drop` or `new_error` (`--limit`, default 20; `regression_count` is always the full count).

### `hub` — Manage agent and skill repos on the LangSmith Hub

The hub stores versioned directories of files grouped into repos of type `agent` or `skill`. Each push creates a new commit; pull downloads a commit's files into a local directory. This is the CLI surface for the `langsmith` Python/JS SDK's hub methods (`pull_skill`, `push_skill`, `pull_agent`, `push_agent`, etc.).

```bash
# Scaffold a starter skill (or agent)
langsmith hub init --type skill --dir ./my-skill --name my-skill

# Push a local directory as a new commit (creates the repo if missing)
langsmith hub push my-skill --type skill --dir ./my-skill

# Pull a commit (latest by default; pin a tag with :ref)
langsmith hub pull my-skill --dir ./out
langsmith hub pull acme/my-skill:production --dir ./out

# Discover, inspect, delete
langsmith hub list --type skill --query foo
langsmith hub list --type skill --source external
langsmith hub get acme/my-skill
langsmith hub delete acme/my-skill --yes
```

Identifiers use `[OWNER/]REPO` format. Omitting owner defaults to `-` (the API's "current tenant" wildcard).

Push excludes `.git/`, `node_modules/`, `__pycache__/`, `.venv/`, `dist/`, `build/`, `target/`, `.next/`, `.cache/`, plus `.env*` files, common secret extensions (`.pem`, `.key`, `.pfx`, `.p12`, `.crt`), and rejects binary or oversize (>1 MiB) files. Pull wipes the destination dir before writing; a non-empty directory, including one pulled into before, asks first; pass `--yes` when stdin is not a terminal (until 1.0.0, a directory pulled into before is still replaced without it, with a deprecation warning).

### `tunnel` and `relay` — Serve private network connections

A private network connection lets LangSmith reach a network it can't reach directly, through a connector running inside that network. These commands run the connector until interrupted. Create the connection in LangSmith first and pass its ID, or use `tunnel connect --quick` to have the command create a personal tunnel for the session.

```bash
# Tunnel: LangSmith reaches the named targets through this machine.
# An http(s):// target also gets a tunnel URL; host:port is raw TCP.
langsmith tunnel connect <connection-id> --target app=http://localhost:8080 --target db=10.0.0.5:5432

# Quick tunnel: LangSmith creates a personal tunnel only you and sandboxes you
# create can call, prints each tunnel URL, and deletes it when this exits.
# If this dies without cleaning up, LangSmith deletes the tunnel five minutes later.
langsmith tunnel connect --quick --target app=http://localhost:2024

# Relay: sandbox traffic matching a relay rule leaves through this machine
langsmith relay connect <relay-id> --allow 10.0.0.0/8 --deny 10.0.9.0/24
```

A relay reaches public addresses on ports 80 and 443 by default. `--allow` widens that and `--deny` narrows it; each rule is a CIDR, an IP address, a hostname, or a `*.` wildcard, optionally followed by `:PORT`. Cloud metadata addresses are always refused.

The connector authenticates with an API key (`LANGSMITH_API_KEY` or a profile with an API key) or with a profile's OAuth login, which it refreshes while it runs.

For a long-running deployment, `langsmith connector run` takes the same settings from environment variables (`LANGSMITH_CONNECTION_ID`, `LANGSMITH_CONNECTOR_TARGETS`, `LANGSMITH_CONNECTOR_RELAY_MODE`, `LANGSMITH_API_KEY` or `LANGSMITH_API_KEY_FILE`, and the rest listed in `langsmith connector run --help`) or a YAML file, and logs JSON. The `langchain/langsmith-connector` container image runs it.

### `agent-server` — Build, run and deploy Agent Servers (experimental)

The LangGraph CLI's commands, for a project with a `langgraph.json`. They read the same file and take the same options as `langgraph`.

```bash
langsmith agent-server new my-app --template new-langgraph-project-python
langsmith agent-server validate
langsmith agent-server dev                     # run the server locally with hot reload
langsmith agent-server dockerfile Dockerfile   # write the Dockerfile
langsmith agent-server build -t my-agent       # build the image with Docker

langsmith agent-server deploy --name my-agent  # build and deploy to LangSmith
langsmith agent-server deploy list
langsmith agent-server deploy logs --name my-agent --follow
langsmith agent-server deploy revisions list <agent-server-id>
langsmith agent-server deploy delete <agent-server-id> --yes
```

Every command signs in the way the rest of the CLI does: `--api-key` or `LANGSMITH_API_KEY` when given, else the profile from `langsmith auth login`. None asks for an API key or writes one to a file. `dev` hands the server the profile, not its token, so the LangSmith SDK inside it signs in on its own. A project `.env` that points `LANGSMITH_ENDPOINT` at another installation must bring that installation's `LANGSMITH_API_KEY`. A workspace that deploys through its own data plane needs an API key for now.

`langgraph up` is not included.

### `self-update` — Update langsmith to the latest version

```bash
# Check if an update is available
langsmith self-update --dry-run

# Update to the latest version
langsmith self-update
```

If langsmith was installed through a package manager, `self-update` won't replace the
binary in place — it points you at the right command instead:

| Installed via | Update with |
| --- | --- |
| Homebrew | `brew upgrade langchain-ai/tap/langsmith-cli` |
| Scoop | `scoop update langsmith-cli` |
| `go install` | `go install github.com/langchain-ai/langsmith-cli/cmd/langsmith@latest` |
| pip | `pip install --upgrade langchain-langsmith-cli` (in a venv, that venv's `python -m pip`) |
| pipx | `pipx upgrade langchain-langsmith-cli` |
| `uv tool install` | `uv tool upgrade langchain-langsmith-cli` |
| `uv pip install` | `uv pip install --python <venv python> --upgrade langchain-langsmith-cli` |
| uv project (`uv add`, `uv sync`) | `uv lock --upgrade-package langchain-langsmith-cli && uv sync` |

Installs from the `install.sh`/`install.ps1` scripts or a direct GitHub Releases download
are updated in place as usual. Pass `--force` to update in place regardless of how
langsmith was installed.

### `setup` — Install LangSmith skills and MCP into coding agents

Detects Claude Code, Cursor, and Codex on this machine and installs the
[LangChain skills](https://github.com/langchain-ai/langchain-skills) and the hosted
LangSmith MCP server into each one. It prints the plan, asks before writing, and a
second run changes nothing. It replaces skills from the retired `langsmith-skills`
package that it installed earlier. It never replaces an MCP entry named `langsmith` or a
skill directory it didn't write unless you pass `--force`. No API key is written:
each agent signs in to the MCP server with OAuth.

| Agent | Skills | MCP server |
|-------|--------|------------|
| Claude Code | `langchain-skills` plugin, via `claude plugin install` | user-scope `langsmith`, via `claude mcp add` |
| Cursor | `~/.cursor/skills/<skill>` | `mcpServers.langsmith` in `~/.cursor/mcp.json` |
| Codex | `$CODEX_HOME/skills/<skill>` | `[mcp_servers.langsmith]` in `$CODEX_HOME/config.toml` |

```bash
langsmith setup                        # detect agents, preview, confirm
langsmith setup --dry-run              # show the plan only
langsmith setup --agent cursor --yes   # one agent, no prompt (repeat --agent for more)
langsmith setup --no-skills            # MCP server only (or --no-mcp for skills only)
langsmith setup --mcp-url https://ls.example.com/api/mcp
```

The MCP URL follows the selected profile or `--api-url`: `https://api.smith.langchain.com/mcp`
by default, `https://<host>/api/mcp` for a self-hosted install. To send agent sessions to
LangSmith as traces, use `langsmith trace setup` below.

### `trace setup` — Trace coding agents to LangSmith

Configure Claude Code or Codex to send full-content traces (prompts, responses, tool
calls) to a LangSmith project, by writing the agent's local config files. Requires an
API key — it is written to the agent config at `0600` (OAuth profiles are not supported
here). Each command previews the exact changes and asks you to confirm (pass `--yes` to skip the prompt), then installs the plugin via the agent's own CLI.

```bash
# Bare: try both Claude Code and Codex (best-effort; an uninstalled agent just fails)
langsmith traces setup

# Configure Claude Code: API key, URL, and project as positional args (bare host gains https://)
langsmith traces setup claude demo-key dev.smith.com shared-claude

# Or take the key + URL from env/profile
langsmith traces setup claude

# Configure Codex (writes ~/.codex/config.toml + ~/.codex/langsmith.json)
langsmith traces setup codex

# Trace to a named project (default: "claude-code" / "codex", or $LANGSMITH_PROJECT)
langsmith traces setup claude --project my-agent

# Override the auto-detected name/email attached to every trace
langsmith traces setup claude --user "Jane Doe" --email jane@example.com

# Pass everything explicitly (self-hosted or a specific workspace key)
langsmith traces setup claude demo-key https://my-host/api/v1 my-team   # all positional

# Apply without the interactive confirmation prompt
langsmith traces setup claude --yes

# Write config only; skip running the plugin install
langsmith traces setup claude --no-install

# Write project-local config instead of user-global
langsmith traces setup claude --scope project    # ./.claude/settings.local.json
langsmith traces setup codex --scope project     # ./.codex/...
```

`trace setup claude` installs the plugin via `claude plugin marketplace add` + `claude plugin install`;
`trace setup codex` fetches it via `codex plugin marketplace add`. Once enabled, the plugin runs on
every session and sends your prompts, responses, and tool output to LangSmith. Your name and
email (auto-detected from `git config user.name`/`user.email`, or set via `--user`/`--email`)
are attached to every trace as `user_name`/`user_email` metadata. Verify Claude Code with
`tail -f ~/.claude/state/hook.log`.

### `mcp proxy` — Trace an MCP server

Run an MCP server through the proxy to trace each tool call, with no changes to the
server. The client talks to the proxy over stdio; the proxy starts the server (or, with
`--url`, forwards to a remote streamable HTTP server) and passes MCP messages through
unchanged. Each `tools/call` becomes a tool run with its arguments and result in
`--project` (default: `$LANGSMITH_PROJECT`, then `default`).

```bash
# Register a traced server in Claude Code (same pattern for Cursor and Codex)
claude mcp add everything -- langsmith mcp proxy --project my-mcp -- npx -y @modelcontextprotocol/server-everything

# Proxy a remote server; --header goes only to --url, never to LangSmith
langsmith mcp proxy --project my-mcp --url https://mcp.example.com/mcp --header "Authorization: Bearer $TOKEN"
```

`--url` must be https unless the host is localhost, and redirects to another host are
refused. Tracing never blocks the server: without LangSmith credentials the proxy warns
on stderr and runs the server untraced. `--header` values are command-line arguments, so
other users on a shared machine can see them in the process list while the proxy runs.

## Filter Options

Most `trace` and `run` commands share these filter options:

| Flag | Description | Example |
|------|-------------|---------|
| `--project` | Project name | `--project my-app` |
| `--limit, -n` | Max results | `-n 10` |
| `--last-n-minutes` | Time window (overrides 7-day default) | `--last-n-minutes 60` |
| `--since` | After ISO timestamp (overrides 7-day default) | `--since 2024-01-15T00:00:00Z` |
| `--error / --no-error` | Error status | `--error` |
| `--name` | Filter by run name (exact match) | `--name ChatOpenAI` |
| `--run-type` | Run type (run commands only) | `--run-type llm` |
| `--min-latency` | Min latency (seconds) | `--min-latency 2.5` |
| `--max-latency` | Max latency (seconds) | `--max-latency 10` |
| `--min-tokens` | Min total tokens; on `trace` commands, the whole trace's total | `--min-tokens 1000` |
| `--tags` | Tags (comma-separated, OR logic) | `--tags prod,v2` |
| `--filter` | Raw LangSmith filter DSL | `--filter 'eq(status, "error")'` |
| `--trace-ids` | Specific trace IDs | `--trace-ids abc123,def456` |

## Local Development

The CLI's code is in [langsmith-go](https://github.com/langchain-ai/langsmith-go) under `cli/`, next to the SDK it calls; this repo holds its `main` package, release tooling, install scripts and agent evals. Both are developed in langchainplus (`sdks/go/cli` and `cli/`).

For local dev, create a wrapper script at `~/.local/bin/langsmith` that loads your `.env` and uses `go run`:

```bash
cat > ~/.local/bin/langsmith << 'EOF'
#!/usr/bin/env bash
set -euo pipefail
cd /path/to/langsmith-go
set -a && source .env && set +a
exec go run ./cmd/langsmith "$@"
EOF
chmod +x ~/.local/bin/langsmith
```

Ensure `~/.local/bin` is in your `PATH` before `~/go/bin`. This way commands like `langsmith sandboxes list` and SSH ProxyCommand entries work without manually sourcing `.env` each time.

### Agent evals

`evals/` holds a fixed task set that an agent runs through the CLI on every release, scored for task success, made-up commands, and tokens. See [evals/README.md](evals/README.md).

### Requirements

- Go 1.23+
- golangci-lint (for linting)

## Releasing

Releases work as in the langsmith SDK repos. [`release-please.yml`](.github/workflows/release-please.yml) keeps a release PR open on langsmith-cli with the next version and its changelog, built from the conventional commit titles of the changes Copybara exports (`test` and `ci` commits are left out). Merging that PR tags the version, creates the GitHub Release, and dispatches [`publish-binaries.yml`](.github/workflows/publish-binaries.yml): GoReleaser cross-compiles linux/darwin/windows on amd64+arm64 and attaches the archives and `checksums.txt`, the Homebrew tap gets a bump PR, and [`scripts/build_wheels.py`](scripts/build_wheels.py) repackages the archives as platform wheels and publishes them to PyPI as `langchain-langsmith-cli`. The PyPI job uses Trusted Publishing from the `pypi` environment, so it needs no token, and it skips files PyPI already has, so a failed run can be rerun.

The CLI's code is in `langsmith-go` (`cli/` and `cmd/`), and this repo builds against the `langsmith-go` commit its `go.mod` requires, a pseudo-version of `langsmith-go` main; no `langsmith-go` release is needed. This repo owns `go.mod` and `go.sum`. When CLI changes reach `langsmith-go` main, the langchainplus export pins `go.mod` to that commit, checks that the CLI builds, and pushes one commit here whose message carries each change's title, so the release PR lists them. Changes to `langsmith-go` outside `cli/` and `cmd/` ship with the next CLI change. Merging the release PR is still what releases. The workflow refuses to release a commit whose `go.mod` has a `replace`, since that would break `go install`. If one is merged anyway, the workflow fails with the way out: remove the `replace`, then revert the release PR and remove its `autorelease: pending` label, and release-please opens a new release PR.

There is no version file to edit: the version is stamped into the binary from the tag via ldflags. The install scripts and `langsmith self-update` both read the latest GitHub Release.

## License

MIT
