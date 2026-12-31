# Changelog

All notable changes to this project are documented here.

## [Unreleased]

## [0.2.8] - Declined answers refused, Windows output fixed and screenshots

### Changed

- The README files in the eight languages state the current number of automated tests, 546.
- The SDK is pinned to its release 0.8.0.2: every reference to HYDRA-UMC-SDK in this repository names the tag v0.8.0.2.
- The copy of the document policy takes the canonical text of the SDK: a `package.json` that does not hold what is expected is refused with a message instead of raising.
- The lock of the shared tools records the current text of the shared files.

### Added

- Screenshots in the README, in the eight languages, and `tools/capture_screenshots.mjs`, which takes them from the web page with made-up data.

### Fixed

- **The hint of the access token field is no longer cut:** the field of the web page is wide enough for the longest of the eight translations, and still takes the whole line on a narrow window.
- **A declined answer of the chat endpoint is refused:** a reply with `finish_reason` `content_filter` was shown as advice when it held some text.
- **`assistant ask` no longer fails when its output is redirected on Windows:** advice with characters outside the system code page (Japanese, Chinese, arrows) ended in an encoding error; it is now written as UTF-8 in that case.

## [0.2.7] - Wider secret redaction and assistant fixes

### Fixed

- **The secret redaction covers more formats and leaves source code readable** (the shared module of the SDK): command flags of mosquitto, sshpass and curl, password names in other languages, `wpa_psk`, `?key=`, Google, Stripe, GitLab, HuggingFace and Telegram keys; `token = open(path)` and `"Bearer " + token` are no longer altered.

- **The open assistant works with the current Claude models through the OpenAI-compatible layer:** they refuse the `temperature` field, which was always sent. `assistant.temperature` can now be `null` to leave it out, and a 400 answer says so.
- **An answer the model stopped at its own length limit is marked as cut** (and one with no text says why).
- **More key formats pasted without a name are redacted** (Google, Stripe, SendGrid, GitLab, Hugging Face, npm, PyPI, Twilio, Telegram, Slack and Discord webhooks, Azure account keys, a password with no user in a URL and `-u user:password`), before the material is sent and in the answer.
- **A material longer than the limit keeps its beginning and its end:** only the beginning was kept, so the error at the end of a long log was not sent.

### Added

- Tests of every refusal of the five contract validators, one damaged field at a time: schema version, arguments, risk level, status, output, duration, error code, signature, list entries, flags and the fields of the tested target.
- Tests of the places where untrusted text may hide in a tool request (a key, a nested value, a list, a tuple, a set) and of the other refusals of the builder: an unregistered tool, a tool that is not implemented and a request that fails its own contract.

### Changed

- The lock of the shared tools records the current text of `tools/status_lights.py` and `tools/universal_readme_check.py`.
- The name and e-mail of the author are now in the file headers.

## [0.2.6] - Hardening and fixes

- **The SDK is pinned to its release 0.8.0.1:** every reference to HYDRA-UMC-SDK in this repository (dependency pins, workflow downloads and the lock file where there is one) names the tag v0.8.0.1.
- **The shared project tool is refreshed:** `doctor` counts a CHANGELOG note written right under the version heading, and the ecosystem release check reports a clear problem when `repositories` is not a list.
- **The README is regenerated from its source:** the iOS app is listed as SwiftUI in the related repositories, in the eight languages.

- **The shared tool lock no longer names the removed workflow:** `tools/shared_tools.lock.json` drops `dashboard-dispatch.yml`, which is not part of the repository any more.

- **No workflow runs on a timer any more:** the scheduled triggers (and the notice sent to the central dashboard, where there was one) are removed, so GitHub Actions only works on the software of this repository when it changes or when a person starts it.

## [0.2.5] - Hardening and fixes

- **The SDK is pinned to its release 0.8.0.0:** every reference to HYDRA-UMC-SDK in this repository (dependency and workflows) names that tag.

- **The contracts checked in CI and the SDK dependency are the current release of the SDK** (0.7.9; they were still on 0.7.4).

- **A number too large for a float is refused instead of failing with an overflow:** every check of a finite number now goes through one helper, and a test keeps `math.isfinite` from being called anywhere else in the package.

- **The token field of the web page has an eye:** it shows what was typed and hides it again (hidden by default, label in the eight languages). A test covers it and a new check (tools/check_password_eye.py, run by its own workflow) fails when a password field is added without one.

## [0.2.4] - Token and password files saved with a byte order mark are read

- **Token and password files saved with a byte order mark are read:** a file written by an editor of Windows as "UTF-8 with BOM" kept the mark in front of the secret, so the credential was refused or could not be sent in a header. The mark is dropped now; a file in another encoding (UTF-16) is refused with a clear message.
- **Files saved with a byte-order mark are indexed:** a JSON file with the mark that some Windows editors add was left out of the knowledge index without a word, and a Markdown file lost its first heading.

- **`server.metrics` reads the answer within a total time:** the answer is read in pieces and cut after 5 seconds in all, so an endpoint that sends a byte now and then cannot keep the tool busy; the result is then `reachable: true, truncated: true, reason: "deadline"` with the samples read so far. A test with a slow local endpoint covers it.

- **A password with an `@` inside a URL is redacted whole:** `scheme://user:pa@ss@host` used to keep everything after the first `@` of the password; the password now ends at the last `@` before the path.

## [0.2.3]

- **Comments describe what the code does, not what it used to do:** docstrings and notes in the source and the tests say the present behaviour and the reason for it. Comments only: no behaviour changes.
- **The evidence bundle is checked by the shared SDK:** the checksum and the shape of a bundle come from `hydra_umc_sdk.evidence_bundle` instead of a copy kept here, so the technician that writes a bundle and the development node that reads it cannot compute them differently. The SDK is the new `sdk` extra; without it a bundle is refused with a message that says so.
- **The SDK pin and the shared tools are up to date:** the SDK dependency names the newest release tag, and the shared tools are the canonical copies again.
- **More tests for the approvals, the outbox, the transport and the command flows, a simulated receiver and a coverage floor:** 65 new tests cover every refusal of the signed approvals and the trust store, the crash and clash cases of the escalation outbox, the real HTTP sender against a simulated receiver that refuses, redirects, hangs up, answers slowly and comes back, and the approval and runbook commands end to end. A `Simulation bench` workflow runs those scenarios and a coverage job fails when the statement coverage falls under its floor.
- **A mistyped runbook directory is refused:** `runbook check` and `runbook run` used to report zero rules for a directory that does not exist; they now say that the path is not a directory. 15 new tests cover the refusal paths of the extra commands (damaged or missing bundle, closed transport, closed rules, bad `--result`, closed approvals, missing key, key pair that is not overwritten).
- **README: the platform statement:** a note says that where the README speaks of the CM5 it means the pilot bench that runs today, and that the target platform of HYDRA-UMC, an NVIDIA Jetson Orin NX 16 GB, is a design that has not been built or tested.
- **An open assistant, closed by default (`assistant` section, `assistant ask`):** the technician can send a verified evidence bundle (its checksum is checked first) or a text file to any OpenAI-compatible chat endpoint and print advice for a person. No model is fixed by the code: `url`, `model`, the key (`apiKeyEnv` or `apiKeyFile`, never the command line), the limits, the temperature, the language (one of the eight) and the system prompt (`systemPromptFile`) are settings of the configuration file, and enabling it without a `model` is an error. It asks only a loopback address unless `allowRemote` is set, plain http to another machine needs `allowPlainHttp`, an address with credentials is refused, a redirect is never followed, what it sends and what it gets back is redacted, the answer is stripped of control characters and cut to `maxResponseChars`, and its text is never parsed into a proposal, a step or an approval. 28 new tests (settings, address and key rules, the request, the answer, a real local endpoint including a redirect and a closed port, and the command). Not run against a real language model, and running one on the Hailo-10H stays open.

- **The default allow-list is checked against the installer of the operating-system project and the server:** `tests/unit/test_default_config_against_os.py` (6 tests; skipped, saying why, when the other checkouts are not next to this one) and the manual workflow "Default allow-list against the installer", which ran them: the data folder and the log are inside the folder `install_server.sh` makes, every unit is one the installer writes, the port is the one of the registry of ports, only loopback and `/opt/hydra-umc/` are named, the route exists in the server and the log file is the one the server writes. Step 1 of the bench list on a real board is still to be done.

- Build version synchronized with `hydra-umc.project.json` and the repository-native version source.

## [0.2.2] - The build test of the repository compiles only on CI or when allowed: for the stacks that compile (rust, go, android, flutter, firmware-c), tools/buildtest.py prints BUILDTEST=SKIPPED with exit status 2 on a plain PC, never a... (and 2 more changes)

- **The build test of the repository compiles only on CI or when allowed:** for the stacks that compile (`rust`, `go`, `android`, `flutter`, `firmware-c`), `tools/build_test.py` prints `BUILD_TEST=SKIPPED` with exit status 2 on a plain PC, never a pass; `ALLOW_LOCAL_BUILD=1` allows it and a CI runner always may. The `python` and `node` stacks are not locked.

- **The text index reads the compatibility ideographs and no longer takes the multiplication and division signs as letters:** the character classes of the tokenizer now use exact ranges (the compatibility block was written with a wrong first character that overlapped the unified ideographs, and the accented Latin range included two symbols).

- **The escalation carries the token of its node, required by default (`transport.nodeTokenFile`, `transport.requireNodeToken`):** the development server gives each node its own revocable token (`node-token issue`); the sender reads it from a file, adds it as a bearer header and never prints it. With the switch on (the default) a send without a readable token (missing, or under 40 characters) is refused before anything leaves; with `requireNodeToken: false` the message goes without the header. A revoked token is a refusal that leaves the item queued. The outbox transport now has its receiving route.

## [0.2.1] - The redaction of a truncated private key runs in linear time: a log excerpt made of many private-key BEGIN markers used to take quadratic time to redact; the search for the truncated block is now one pass, with a test on... (and 2 more changes)

- **The redaction of a truncated private key runs in linear time:** a log excerpt made of many private-key BEGIN markers used to take quadratic time to redact; the search for the truncated block is now one pass, with a test on hostile input.

- **Bench test script:** `docs/BENCH_TESTS.md` lists the checks of the default configuration that need a real Compute Module installation, all marked not executed.

- **The knowledge index can be kept on disk between runs, closed by default:** the new `knowledge` section of the configuration file (`enabled`, `directory`, `maxStoredFiles`) stores the chunks of every indexed file in a versioned JSON file, so a later process reads again only the files whose modification time or size changed; a damaged or foreign store is ignored and made again, and a vanished file leaves it.

## [0.2.0] - A signed outbox for escalations, deterministic runbooks written in Markdown, Ed25519 approvals bound to one proposal and a health snapshot that reports the drift

- **The escalation outbox has a real transport, closed by default:** `escalation queue` puts a verified evidence bundle in the outbox and `escalation send` posts each pending item as a signed `incident-transport/1` message (HMAC-SHA256, nonce, time) to the configured address; an item leaves the queue only when the receiver answers 2xx with `"ok": true`. The secret comes from a file or an environment variable, plain http to a remote host and redirects are refused. Tested against a local HTTP server.
- **A deterministic rule engine with Markdown runbooks, closed by default:** `runbook check` and `runbook run` match runbooks (front matter with conditions on tool results, sections with the diagnosis, steps and rollback, texts in the eight languages) against tool results and build grounded maintenance proposals; the same results always give the same proposals and the engine cannot run a step. A runbook example is shipped.
- **Signed approvals with Ed25519 and a trust store of public keys with aliases, closed by default:** `approval keygen|trust|sign|verify` bind an approval to one action on one exact proposal, with a validity limit set in the configuration and optional single use; the private key never leaves the approver and is refused inside a git tree. Needs the optional `cryptography` package (the `approvals` extra).
- **A health snapshot of the node:** `tools snapshot` runs the health tools for everything the configuration lists, saves a baseline evidence bundle and reports what changed since the previous one; old baselines are archived, never deleted. An example systemd timer is in the CLI reference.
- Four new sections of the configuration file (`transport`, `runbooks`, `approvals`, `snapshot`), each with an `enabled` switch that must be a real boolean and every tuned value in the file.

## [0.1.9] - Two optional tools for the journal and the server metrics, closed by default

- **Two optional tools for the journal and the server metrics, closed by default:** `journal.read` reads a bounded window (at most 500 lines) of the systemd journal of an allow-listed unit (`journalctl -u <unit> -n N -o cat --no-pager`, the unit always a separate argument), redacted like the logs; `server.metrics` makes one GET of an allow-listed metrics endpoint with the client name `technician` in `X-Hydra-Client` (so the server can manage its access like that of any other client) and returns only numeric samples (at most 200, optionally filtered by a name prefix), never the raw text. Both are refused before anything is read until the configuration file turns them on: `"tools": {"journalRead": {"enabled": true, "units": [...]}, "serverMetrics": {"enabled": true, "targets": {"name": "http://127.0.0.1:3000/metrics"}}}`; the switch must be a real boolean and a key it does not know is an error. The tool list now has 12 tools, all at the OBSERVE level. Tested, including the closed state, the allow-list, the bounds, the redaction and the configuration file.

## [0.1.8] - The test count out of the manifest notes and the universal README

- **The notes of the project manifest no longer carry a hand-written test count:** the counts went out of date at every change; the number of tests is stated by the README, which is checked against the code.
- **README in the universal layout:** the README and its seven translations follow the layout that the four families share (22 sections in a fixed order), with an architecture picture and a repository-structure picture drawn from `docs/architecture.json` and `docs/structure.json`; the CI validator checks both pictures and the file tree.

- **The layout of the README is checked in the CI:** the validator runs `tools/universal_readme_check.py` and lists, as a warning, what differs from the universal layout of the README.

## [0.1.7] - The knowledge index is kept between searches of a process and chaining the commands without carrying files by hand

### Firmware and protocol

- **A ToolResult names its tool and can be signed.** The result has the optional fields `tool` and `signature`; with a local key (`HYDRA_UMC_LOCAL_TECHNICIAN_RESULT_KEY` or `..._FILE`, outside the repository) the dispatcher signs every result with HMAC-SHA256 over its canonical JSON, and building an evidence bundle refuses a result that is unsigned, forged or presented for another tool. Without a key nothing changes; a result that names a tool different from the one it is presented for is refused either way.
- **The execution policy is on the real path**: `dispatch` asks `policy.execution_mode.decide()` with the mode of the configuration (diagnosis-only by default) before any handler runs, so a tool added later above OBSERVE is refused unless the mode and an approval allow it. Every tool registered today is read-only and still runs.
- The secret redaction is the shared copy kept by the SDK (`tools/canonical/redaction.py`), identical to the one of the ops agent, and it passes the same shared cases (`tests/redaction_vectors.json`). It now also redacts JWTs, `Authorization: Basic` headers by name, OpenAI-style keys with a digit and `Bearer` forms the previous copy missed, and keeps ordinary prose such as "Basic configuration" readable.

### Tests, builds and checks

- The CI runs the suite on Python 3.11, 3.12 and 3.13 (the package claims `>=3.11`), lints the sources with ruff (unused imports and variables, `zip` without `strict`, fixed in the tests), and the step that ran the tests is named for what it does.
- Building no longer changes the version; raising it is the explicit `bump` command (`python tools/hydra_project_tool.py bump`). The build scripts only report the version they built, and CI fails if a build script runs a bump.
- The build and run scripts use the Python of the `.venv` directly instead of an activate script, and create the venv with the `py` launcher when there is one; CI fails if a script activates a venv.
- `bump_version.py` carries MINOR into MAJOR like the shared utility, and a test keeps the two equal.
- 20 new tests (275 in all).
- **Audit journal.** With `--audit-log PATH` (or `HYDRA_UMC_LOCAL_TECHNICIAN_AUDIT_LOG`, or `auditLog` in the configuration file, with `maxBytes` and `backups`) every tool request is written to an append-only JSONL journal before it runs and its outcome after (result or refusal), redacted, each line carrying the SHA-256 of the previous one and the file rotated by size with the chain continuing across files. A request whose first line cannot be written is not run. New `audit-verify PATH` command checks the chain and says where it breaks. Off by default.
- Added `tools/hydra_project_tool.py`: the same `validate`, `test`, `version`, `status` and `bump` commands in every repository. The checks run with `HYDRA_UMC_CI=1` and fail if the version changes; only `bump` changes it.

### Other changes

- **The knowledge index is kept between searches of a process.** A file is read and chunked again only when its modification time or size changed, and the index of a root is rebuilt when any file appeared, vanished or changed (`knowledge.index.cached_index`); the read-only API stops re-reading the whole root on every query. Bounded to 4096 files; in memory only (a persisted, versioned index is not done). Pruned directories and the total byte limit were already there.
- **Chaining the commands without carrying files by hand.** `tools call --output FILE` (and the same for `escalation evidence` and `escalation propose`) writes the result to a file that is replaced whole, and `escalation propose --from-bundle FILE` cites the evidence of an assembled bundle after verifying its checksum, so the tool result files are not needed again. A refusal exits `2` and a tool that answers with an error exits `1`.
- **`process.list` judges what a process runs, not every word on its command line**: a process matches when the pattern is in argv[0], or, when argv[0] is an interpreter (python, node, a shell...), in the script or module it was given. A `grep`, `journalctl -u`, `tail -f ...log` or an editor that merely mentions the name no longer reports the program as running.
- **`service.status` says more**: it reads `systemctl show` (active state, sub-state, how the last run ended, how many times systemd restarted the unit, the exit status of the main process) with `--` before the unit name, and falls back to the plain `is-active` when `show` cannot answer. `active` and `reason` keep their meaning.
- **The escalation outbox is harder to corrupt**: a queue entry is created exclusively (a hard link of the finished file), so two processes queueing one id cannot both win; `enqueue` answers `queued`, `duplicate` or `conflict` (another payload under a used id keeps the first and sets the second aside in `corrupt/`); `*.tmp` files left by a dead process are set aside (not deleted) when the outbox opens; `mark_sent` never overwrites the record of what was sent; and `flush` treats any exception of the transport as "not confirmed". The outbox is still not wired to a transport.
- The banner follows the animated style of the ecosystem banners, with the name, the kind and the technologies of the project.

## [0.1.6]

- Build version synchronized with `hydra-umc.project.json` and the repository-native version source.
- The licence is written as GPL-3.0-or-later in every header and in the package metadata.

## [0.1.5] - A read-only local API and web page

- **`serve`:** a local HTTP API and a single-page web UI over what the technician has already produced: the tool registry, the ToolResult, EvidenceBundle and MaintenanceProposal files of a data directory, the project manifests and the document index of the allow-listed knowledge sources. It answers GET only (every other method gets 405 and its body is never read), writes nothing, runs no tool and calls no model.
- **Access:** it binds to `127.0.0.1`; any other address is refused unless a bearer token of at least 24 characters is set (from a file or the environment, never from the command line, compared in constant time); on loopback a Host header that is not a loopback name is refused.
- **Contained:** items are found by listing their folder and matching the id, so `..`, encoded separators, absolute paths and links match nothing; a document is served only if the index listed it; a file over 1 MiB is refused, lists are paged and capped at 500 entries, and a document answer is cut at 200,000 characters and says so. Every answer goes through the same redaction as the CLI.
- **The page:** it needs nothing from the internet and works offline (a Content-Security-Policy allows only its own origin), is keyboard and screen-reader friendly, adapts to narrow screens and to light and dark colours, and is available in English, Spanish, German, French, Italian, Japanese, Chinese and European Portuguese with the browser language as the first choice.
- **Redaction was quadratic:** the patterns that start with an identifier-like run rescanned the rest of the run from every position, so a megabyte of letters in a log, document or result took days to redact. They now start only at the beginning of a run and the URL patterns bound each part (a password over 1024 characters inside a URL is the one thing left unredacted); a megabyte now takes under a second.
- **Docs:** new `docs/WEB_API.md`; the README in eight languages, the CLI reference and the security model describe the new command and its limits.
- 255 tests: every endpoint, refused methods, path traversal, oversized items and lists, redaction, the token and Host rules, the page's offline and accessibility guarantees and the eight language files.

## [0.1.4] - Secrets stay out of every output, proposals need real evidence

- **Redaction:** a secret given as a separate command-line argument (`--token VALUE`, `-api-key VALUE`), which is the usual way, was not redacted although the changelog and a comment said it was. It is now, together with Basic authorization, cookies, GitHub/Slack/AWS/API-key shaped tokens and tokens used as a URL userinfo.
- **One exit point:** `output` and `evidence` of every ToolResult are redacted where the result is built (a credential in a configured target or in an exception message used to pass through), and every free-text field of an EvidenceBundle (reproduction steps, manifests, impact, actions, failed tests, validation result) is redacted before its checksum.
- **Grounding:** `escalation propose` accepted any JSON with an `evidence` key as an observed result, so any claim could be "grounded". Every result in the pool must now be a valid ToolResult with status `ok`, and a malformed result file is a one-line refusal instead of a traceback.
- **Untrusted text:** `UntrustedText` is a `str` subclass and could be passed as a tool name, reason or argument; building a ToolRequest now refuses it at run time.
- **Knowledge index:** the walk prunes `.git`, `node_modules`, virtual environments and build folders, skips lock files, stops at 500 files or 64 MiB in total and no longer lists the whole tree before applying its limit.
- **Configuration and arguments:** a `--config` file is validated (known keys, lists, absolute paths, ports 1-65535; a bare string for `systemdUnits` used to become a tuple of single letters), a boolean is no longer taken as a line or result count, a non-UTF-8 manifest is "not found" in `update.pending` like in `manifest.read`, and URTC projects are read from their own `urtc.project.json`.
- **Contract wording:** `status: ok` means the tool ran (a closed port is a finding inside `output`) and is now documented that way; the proposal schema no longer claims a proposal is always PREPARE level or below.
- **Scripts and docs:** `run.bat` keeps the real exit code and pauses only without arguments, the build compiles the whole package, and the manifest notes, SECURITY.md, SUPPORT.md, the architecture, security model, contracts, CLI reference and maturity documents describe what exists today (211 tests).

## [0.1.3] - Redaction and bounds at every boundary, durable outbox

- `network.connectivity` no longer follows a redirect: it reports the redirect status as the endpoint's answer, so an allow-listed endpoint cannot send the probe to a host or an `ftp:` URL nobody listed. A connection reset or a malformed status line now reads as "unreachable" instead of a tool error.
- `process.list` redacts secrets in each command line (that is where `--token X` and `--password X` live) and bounds its length, and no longer reports the technician's own process as a match.
- `knowledge.search` redacts and bounds each returned excerpt (`textTruncated` says when it was cut), and the index no longer aborts when one file is not valid UTF-8 or a symlink under the root points outside it: those files are skipped and listed.
- `manifest.read` refuses a manifest over 1 MB, treats one that is not UTF-8 as not found, and returns only short strings for its four fields.
- `update.pending` understands four-component versions (0.8.0.0) by using the updater's own parser, and reports an unreadable local version instead of failing.
- The escalation outbox writes each entry durably (flushed to disk before the rename), cleans up after a payload that cannot be serialised, and moves an unreadable or badly named entry to `corrupt/` instead of letting it block every escalation queued behind it.
- An evidence bundle redacts its log excerpts again when it is assembled, because the tool results it is built from may have been stored or edited since `logs.read` redacted them.
- The CLI reports an unreadable or malformed `--config`, and a payload that is not UTF-8, in one line instead of a traceback.
- Added 23 tests for all of the above (197 in total); documented the redaction scope and the config error; added the Portuguese README and the execution-mode and outbox modules to the directory tree of every README.

## [0.1.2] - Diagnosis-only mode and an outage-proof escalation queue

- **`policy/execution_mode.py`:** `DIAGNOSIS_ONLY` is the default and refuses every action
  above observe, approval or not. `ASSISTED` still refuses one unless a human approval
  record names that exact action, names a person and carries a signature the caller
  verified against the operator's policy. Model text never enters the decision.
- **`escalation/outbox.py`:** escalations are written to disk first, marked sent only when
  the receiver confirms, survive a restart and a network outage, are never sent twice and
  are never duplicated by queueing the same id again. Eleven new tests.

## [0.1.1] - Fase 5's own first real slice: a real CLI over tool calls and escalation

`cli.py` gains three new real command families, none of them a new
source of authority - each only ever calls the same real,
already-tested code path every unit test already exercises:

- **`tools list` / `tools call`.** `tools call` builds a real
  `ToolRequest` (`knowledge/trust.py`'s own
  `build_tool_request_from_model_output()`) and runs it for real through
  `dispatch_tool_request()`, printing the resulting `ToolResult` as
  JSON. `--config` points to a JSON `OrchestratorConfig`
  (storagePaths/ports/connectivityTargets/systemdUnits/ecosystemRoot/
  logSources/processPatterns/knowledgeSources); omitted, defaults to
  `default_config()`. Still only ever reaches an OBSERVE-level tool -
  nothing above OBSERVE is implemented anywhere in this codebase, so
  this CLI cannot reach it either.
- **`escalation evidence`.** Builds a real `EvidenceBundle`
  (`escalation.evidence.assemble_evidence_bundle()`) from one or more
  already-produced `ToolResult` JSON files (typically
  `tools call ... > result.json` first).
- **`escalation propose`.** Builds a real `MaintenanceProposal`
  (`escalation.proposal.propose_maintenance()`), grounded against the
  same real `ToolResult` files - never generates `diagnosis`/`steps`/
  `rollback` itself, a human operator supplies them.

Deliberately scoped to what lives inside this one repo - the rest of
Fase 5 (a real API integrated into HYDRA-UMC-SERVER/Studio, then voice)
stays separate, cross-repo work for a later delivery, not rushed into
this one. 11 new tests.

## [0.1.0] - Fase 4: escalation - real EvidenceBundle assembly and MaintenanceProposal construction

New `escalation/` package, two independent pieces:

- **`escalation/evidence.py` - `assemble_evidence_bundle()`.** Turns a real
  batch of already-run, already-validated OBSERVE-level `ToolResult`s into
  a real, `contracts.validate("EvidenceBundle", ...)`-passing bundle -
  mirrors HYDRA-UMC-OPS-AGENT's own `incident.py`: pure derivation from
  already-observed data, never an AI call. `componentVersions`,
  `relevantManifests`, `redactedLogExcerpts` and `reproductionSteps` are
  mechanical extraction from real tool output; `checksum` is a real
  SHA-256 over the bundle's own deterministic content. Every input
  `ToolResult` is re-validated here too, never merely trusted because a
  caller labeled it one.
- **`escalation/proposal.py` - `propose_maintenance()`.** A real
  constructor/validator for `MaintenanceProposal`, deliberately NOT a
  generator: there is no inference engine yet (Fase 2), and this
  project's own non-negotiable principle - the AI never gets authority by
  generating a response - rules out fabricating a diagnosis or a
  remediation plan. Today only a human operator supplies
  `diagnosis`/`steps`/`rollback`; the one real guardrail this module adds
  beyond bare contract validity is that every `citedEvidence` entry must
  be grounded - it must literally be the `evidence` field of some
  already-observed `ToolResult` passed as `evidence_pool`, or the
  proposal is refused outright (`UngroundedEvidenceError`). `confirmationRequired`
  is never a caller-supplied boolean - it is always exactly what
  `policy/risk_levels.py`'s own `POLICIES` already says for the proposal's
  declared `risk`.

Nothing in this codebase can act on a `MaintenanceProposal` yet - Fase 4
only ever builds and validates one; execution stays Fase 5+'s own,
separate, human-confirmed concern. 15 new tests.

## [0.0.9] - Fase 1: retrievable knowledge index (real, complete)

`knowledge/index.py` is a real, local TF-IDF search engine over an
allow-listed root directory - the tokenize/build_index/search kernel is
ported unchanged from HYDRA-UMC-DOCS-QA's own already-tested `index.py`
(same accented-Latin + CJK-bigram tokenizer, same fenced-code-block
heading guard); new here is bounded ingestion for both Markdown
(heading-scoped chunks) and JSON (one whole, pretty-printed file per
chunk - a manifest or contract schema is never usefully split
mid-object), capped by a real per-file byte size and a total indexed-file
count so even a legitimately allow-listed root cannot become an
unbounded read. Wired as the tenth OBSERVE-level tool, `knowledge.search`
(`orchestrator/dispatch.py`), through a new
`OrchestratorConfig.resolve_knowledge_source()` (`orchestrator/allowlist.py`)
- a caller only ever names an already allow-listed symbolic source, never
a raw path, and every real match returned is still wrapped as
`UntrustedText` before it ever leaves the handler, same injection-defense
boundary every other tool already respects. 16 new tests.

## [0.0.8] - Real CI bug fixed: update.pending's own optional-dependency tests

`UpdatePendingTests` documents its own intent in its docstring - stay
deterministic and offline "regardless of whether the optional
`update-check` extra happens to be installed" - but
`unittest.mock.patch.multiple()` (used without `create=True`) can only
patch a module attribute that already exists. `dispatch.py`'s own
lazy `hydra_umc_updater` import only ever *defined* `_updater_parse_manifest`
and friends on a successful import; on `ImportError` it left them
undefined entirely. Every environment without `hydra-umc-updater`
installed as a sibling package - including this repo's own GitHub
Actions CI - hit a real `AttributeError` on 5 of these tests, not the
honest degraded-mode result the suite was written to exercise. Fixed
by defining those names as `None` placeholders on `ImportError`; every
real call site already guards on `_HAS_UPDATE_CHECK` first, so this
changes no runtime behavior.

## [0.0.7] - Python validation now matches the normative schemas' own type/format constraints

- **List elements were never type-checked:** `_require_list()` only
  checked the container's own type/length - every list field (across
  all 5 contracts) declares `"items": {"type": "string"}` in its
  normative `contracts/*.schema.json`, but a number, `null`, or nested
  object anywhere in the list used to sail through silently. Now
  rejected element-by-element, matching the schema.
- **`durationMs` accepted non-finite values:** `duration < 0` alone is
  not a finiteness check - NaN compares `False` against everything, and
  Python's own `json.loads()` accepts the bare `NaN`/`Infinity` tokens
  by default even though real JSON has no such literals. Now rejected
  via an explicit `math.isfinite()` check.
- **`timestamp`/`date` ignored their own declared `"format": "date-time"`:**
  a JSON Schema validator does not enforce `format` unless a
  format-checking plugin/flag is explicitly turned on, and this
  hand-written validator never checked it at all - any non-empty string
  passed. New `_require_iso_timestamp()` parses with
  `datetime.fromisoformat()` (Python 3.11+, already required), applied
  to `ToolResult.timestamp` and `EvidenceBundle.date`.
- 5 new regression tests.

## [0.0.6] - Fase 3 complete: the 9th and last real OBSERVE-level tool handler (update.pending)

`update.pending`'s own real integration boundary is now wired - the one
tool that genuinely needed a dependency on another project rather than
just its own filtering/allow-list design. Reuses HYDRA-UMC-UPDATER's
already-tested GitHub discovery (`github_client.fetch_all`), manifest
parsing (`project_manifest.parse_manifest`) and version comparison
(`version_parse.Version`) instead of a second, silently-drifting copy of
any of it - the same "delegate to the real logic elsewhere" principle
HYDRA-UMC-OS-REBUILDER's own `ecosystem_plan.py` already applies.
`hydra-umc-updater` is an OPTIONAL dependency (the new `update-check`
extra) - imported lazily, guarded by `_HAS_UPDATE_CHECK`, so every other
tool in this package stays usable on a bare stdlib-only install;
`update.pending` itself degrades honestly (`available: false`) when the
extra is not installed, never a crash on import. The project name
argument reuses `manifest.read`'s own real allow-list boundary
(`resolve_project_manifest_path` - `PROJECT_NAME_PATTERN` + must resolve
under `ecosystem_root`) rather than a second, redundant one.

**Fase 3 is now complete: all 9 of the 9 declared OBSERVE-level tools
have a real handler** (`service.status`, `storage.usage`,
`network.port_status`, `network.connectivity`, `system.temperature`,
`manifest.read`, `logs.read`, `process.list`, `update.pending`). Also
fixed two real, unrelated staleness bugs found while closing this out:
`docs/SECURITY_MODEL.md` still said "every single one is still
`implemented=False`" (a Fase 0 sentence never updated across 6/9, 7/9 and
8/9), and this package's own `pyproject.toml` description still said
"Fase 0 only".

Verified: 117 tests + 28 subtests passing (2 skipped on a host with no
real `/proc`, exercised for real on Linux CI) (`tests/unit/`,
`tests/adversarial/`), `tools/ci_validate.py` PASS.

## [0.0.5] - Fase 3: an 8th real OBSERVE-level tool handler (process.list)

`process.list`'s own separate design need ("which processes even count
as relevant is a real open design question") is now answered the same
way every other handler here already answers it: only ever a symbolic
name an operator explicitly allow-listed. New `OrchestratorConfig.process_patterns`
(symbolic name -> a real substring) resolves to a real read-only
`/proc/<pid>/cmdline` scan (`dispatch._list_proc_matches()`) - the same
mechanism `ps` itself is built on, no subprocess spawned - capped at 20
real matches, never a raw, unfiltered process table. Honestly degrades
with `available: false` on a host with no real `/proc` (this dev machine
included), the same convention `system.temperature`/`service.status`
already use. `default_config()`'s new real entry: `vision_streamer_worker`
-> `hydra-umc-vision-streamer`, HYDRA-UMC-SERVER's own real camera
process supervisor spawns these directly via `child_process.spawn` with
no systemd unit of their own, so `service.status` can never see them -
`process.list` is the one real way to check whether a camera worker is
actually alive.

Fase 3 is now 8 of 9 tools (`update.pending` remains - see
`dispatch.py`'s own module doc comment for why it needs its own
separate design).

Verified: 109 tests + 28 subtests passing (2 more skipped on a host with
no real `/proc`, exercised for real on Linux CI) (`tests/unit/`,
`tests/adversarial/`), `tools/ci_validate.py` PASS.

## [0.0.4] - Fase 3: a 7th real OBSERVE-level tool handler (logs.read)

`logs.read`'s own separate design need (called out since Fase 3's first
slice) is now real: `OrchestratorConfig.log_sources` (a new, separate
symbolic-name namespace, same pattern as `connectivity_targets`) resolves
to exactly one real, allow-listed FILE - never a directory or glob, never
a raw path a retrieved document could supply. `dispatch._handle_logs_read()`
tails at most 500 lines (default 50) within a bounded 1 MiB read window
of the file's own tail (so a request against a log that has grown large
still costs a fixed amount of memory, not one scaling with the file's own
size), and pipes every line through `knowledge.redaction.redact_lines()`
before it ever leaves the handler. A missing log file is a real, honest
`exists: false` result, not an error - a service that has not logged
anything yet is a legitimate state, not a failure. `default_config()`'s
own real entry: `server_log` -> HYDRA-UMC-SERVER's own documented
`LOG_FILE` constant, at its real installed path on the CM5.

Fase 3 is now 7 of 9 tools (`process.list` and `update.pending` remain -
see `dispatch.py`'s own module doc comment for why each needs its own
separate design).

Verified: 103 tests + 28 subtests passing (`tests/unit/`,
`tests/adversarial/`), `tools/ci_validate.py` PASS.

## [0.0.3] - Fase 3: a 6th real OBSERVE-level tool handler (network.connectivity)

Wires `network.connectivity` to a real handler in
`orchestrator/dispatch.py`, a genuinely different check from
`network.port_status` (already real since 0.0.2): a real HTTP GET
against an allow-listed URL, reporting the endpoint's own real status
code, rather than a bare TCP connect - the same real distinction
HYDRA-UMC-OPS-AGENT's own `inventory.py` already draws between
`check_systemd_unit_health()` and `check_http_health()`. Only
`http`/`https` schemes are ever opened (mirrors that same file's own
`_SUPPORTED_HTTP_SCHEMES` guard); a real HTTP error response (4xx/5xx)
is still reported as `reachable: true` with the real status code, since
the endpoint did answer - a genuinely different, more informative
outcome than a connection that never got a response at all.

New `orchestrator/allowlist.py` field `connectivity_targets` (symbolic
name -> a real, fixed URL), kept in its own namespace rather than
folded into `ports` - conflating "is one of this host's own expected
services listening" with "can this host reach a real endpoint and get
an answer" would make the tool answer the wrong question for whichever
entry happened to be resolved. `default_config()` now also targets
HYDRA-UMC-SERVER's own real `GET /api/hydra-info`.

Fase 3 is now 6 of 9 tools (`process.list`, `update.pending`,
`logs.read` remain for a later slice, each for the same real reasons
already documented in `dispatch.py`'s own module comment). 8 new tests
(3 real local HTTP servers via `http.server.HTTPServer` covering
reachable/HTTP-error/unreachable, an allow-list refusal, a
non-http(s)-scheme refusal, plus 2 direct `resolve_connectivity_target`
unit tests and 1 new adversarial case proving a poisoned document's own
text can never smuggle in an arbitrary URL). 93 tests total (was 85),
including 28 subtests. README x7 + CHANGELOG updated throughout.

Verified: 93 tests + 28 subtests, ci_validate PASS.

## [0.0.2] - Fase 3: the first 5 real OBSERVE-level tool handlers

`policy/tool_matrix.py` declared 9 OBSERVE-level tools, all
`implemented=False` since Fase 0. This wires the first 5 to a real
handler (`orchestrator/dispatch.py`): `service.status` (real
`systemctl is-active`, degrading honestly with no guessed reading when
`systemctl` itself isn't on PATH - same pattern as HYDRA-UMC-OPS-AGENT's
own `inventory.py`), `storage.usage` (`shutil.disk_usage`),
`network.port_status` (a real `socket.create_connection` probe),
`system.temperature` (the real Linux thermal-zone sysfs path
HYDRA-UMC-SERVER's own `getSystemMetrics()` reads, same honest
degradation elsewhere), and `manifest.read` (a real
`hydra-umc.project.json` read). The other 4 (`process.list`,
`network.connectivity`, `update.pending`, `logs.read`) stay
`implemented=False` on purpose - each needs its own separate design
(filtering, redaction, or a real HYDRA-UMC-UPDATER integration boundary),
not an oversight.

None of these 5 handlers accepts a raw path/host/port/unit name directly
from `ToolRequest.arguments` - new `orchestrator/allowlist.py` resolves
only a short, symbolic name against a fixed `OrchestratorConfig`
(`default_config()` targets this ecosystem's own real, documented
conventions: `hydra-umc-server.service`, `127.0.0.1:3000`,
`/opt/hydra-umc/server/data`, per HYDRA-UMC-OS's own provisioning
scripts). `manifest.read`'s own project name is checked against the real
`HYDRA-UMC|URTC` naming pattern AND confirmed to resolve as a direct
child of the configured root before ever being read - real defense in
depth against a poisoned document's own text trying to name an arbitrary
target.

Fase 0's own adversarial exit-criterion test file is extended, not
narrowed: a now-implemented tool CAN be turned into a real `ToolRequest`
(the honest, intended new behavior), but new adversarial cases prove a
poisoned "name" argument (a path-traversal shape, an unlisted host/port,
an unlisted systemd unit) is still refused by the allow-list before ever
reaching a real filesystem/network/subprocess call. 85 tests total (was
50), including 28 subtests.

No inference engine, no RAG index, and no HYDRA-UMC-SERVER integration
exist yet - those are still later phases, see README ROADMAP.

## [0.0.1] - Fase 0: inventario y base de seguridad

First phase of six (see the README's own Roadmap section for the full plan).
This one only: the tool/risk-level matrix (`policy/risk_levels.py`, six
levels INFORM through PHYSICAL_ACTION - the top two explicitly
unimplemented; `policy/tool_matrix.py`, a real allowlist of OBSERVE-level
tool names, none wired to a real handler yet), the five real minimal
contracts this project's own plan defines (`contracts/*.schema.json` +
`contracts.py`: ToolRequest, ToolResult, MaintenanceProposal,
EvidenceBundle, PatchVerificationReport), real secret redaction ported
from HYDRA-UMC-OPS-AGENT's own already-tested `log_redaction.py`
(`knowledge/redaction.py`), and this phase's own literal exit criterion:
a real adversarial test (`tests/adversarial/test_injection_defense.py`)
proving a malicious retrieved document can never trigger a tool call or
leak a secret - the orchestrator boundary only ever accepts a real,
schema-validated `ToolRequest` built from already-typed, already-separated
fields (`knowledge/trust.py`'s own `build_tool_request_from_model_output()`),
never free text parsed for a command.

No inference engine, no RAG index, no real tool execution, and no
HYDRA-UMC-SERVER integration exist yet - those are later phases, see
README ROADMAP.
