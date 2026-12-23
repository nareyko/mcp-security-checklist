# How to judge each check from files

Read this with checklist.md. IDs match.

"Source" says where the answer usually is:

- **repo**: the server's code, manifest, lockfile, Dockerfile, CI files
- **config**: the client MCP configuration
- **owner**: a person or a running system. Files rarely answer these. Without a document that answers it, the status is "cannot tell".

Pass and fail lines are minimum bars. If the evidence is mixed, use the worst status and explain.

## MCP09 Shadow MCP servers

| ID | Source | Pass | Fail | Watch for |
| --- | --- | --- | --- | --- |
| MCP09-1 | owner | An inventory file lists every server with owner, version and start method. | An inventory was given and entries lack one of these. | One client config is not an inventory. It shows one machine. |
| MCP09-2 | owner, config | Each inventory entry has the transport and address. | An inventory was given and does not. | With only a repo, list the transports it supports in the note and use "cannot tell". |
| MCP09-3 | owner | A written approval step names who approves. | A policy exists and has no named person. | |

## MCP04 Supply chain and dependency tampering

| ID | Source | Pass | Fail | Watch for |
| --- | --- | --- | --- | --- |
| MCP04-1 | config, repo | Every start command has an exact version, digest or commit. | A bare `npx name`, `uvx name`, `@latest`, a range, or an image tag `latest`. | With only a repo, judge the client configs and install commands that it ships or documents, and say so. |
| MCP04-2 | config, repo | The name in the start command equals the name in the project's own manifest. | The names differ, or the package belongs to another project. | You cannot check the registry offline. Say that package ownership in the registry was not checked. |
| MCP04-3 | owner | A document or a scheduled job covers this server's advisories. | | Dependabot or an audit job covers the dependencies. It does not cover advisories for the server itself. |
| MCP04-4 | repo | A lockfile with hashes exists and the image build uses it in strict mode, such as `npm ci`, `uv sync --frozen` or `pip --require-hashes`. | No lockfile, or the image build ignores it. | Note a base image that is pinned by tag only. If no image is built, judge the lockfile and say so. |

## MCP07 Insufficient authentication and authorization

For a server with stdio only, MCP07-1, 2, 3 and 5 are "not applicable". Cite the transport code. If HTTP exists behind a flag, judge it.

| ID | Source | Pass | Fail | Watch for |
| --- | --- | --- | --- | --- |
| MCP07-1 | repo | The credential check runs before every route handler. | Any route answers before the check. This includes health and metrics, because the check names them. | List the routes in code order. State what an open route returns, so the reader can judge the effect. |
| MCP07-2 | repo | Both `Host` and `Origin` are compared with exact allowed values. | One of them is not checked, or the comparison is a substring or prefix match. | Library options that are off by default. An allow list that is never set. If the library code is not in the repo, say its behaviour was not checked. |
| MCP07-3 | repo, config | The default bind address is loopback in every run mode. | All interfaces is the default outside a container, with nothing that limits access. | Container images usually bind 0.0.0.0. Then the published port and firewall decide, so that mode is "cannot tell" unless the run command limits it. |
| MCP07-4 | repo | Each tool call goes through a check of the caller's rights. | Rights are checked at session start only, or different callers should have different rights and the code does not tell them apart. | One shared token that is checked on every request passes only if all callers are meant to have the same rights. Write that limit down. A stdio server runs with the rights of the local user. |
| MCP07-5 | repo | No code path gives extra rights because of a proxy header or a proxy address. | `X-Forwarded-*`, `Forwarded` or a trusted-proxy setting skips or weakens a check. | Record the search you ran. |

## MCP01 Token mismanagement and secret exposure

| ID | Source | Pass | Fail | Watch for |
| --- | --- | --- | --- | --- |
| MCP01-1 | owner, repo | Docs or config show a minimal scope and an expiry. | The docs ask for an admin or full-access token without need. | The scope of the real token is not in the files. |
| MCP01-2 | repo, owner | Every log call, error path and tool result was traced and none can carry a secret. | A log, error, trace or tool result can carry a token or key. | Secrets in URL query strings. Raw upstream errors. Raw upstream records in tool results. Debug level. The log search in the check needs a running system. If one path is unclear, use "cannot tell". |
| MCP01-3 | repo | The client compares the authorization server with an expected value, or takes it only from the operator's config. | It takes the address from a remote response without a check. | "Not applicable" when the server has no OAuth client code. |
| MCP01-4 | config, repo | The code reads the environment or a secret store, and no client config or env file is in the target. | A literal secret in a config, or in a file tracked in the repo. | With a client config or env file, zero matches is "cannot tell", not a pass. See the rule in SKILL.md. Do not print the value. An example with a placeholder is not a fail. Note it if it teaches people to paste keys into a config. |

## MCP02 Privilege escalation through scope creep

| ID | Source | Pass | Fail | Watch for |
| --- | --- | --- | --- | --- |
| MCP02-1 | owner, repo | A per-agent list of allowed tools exists and the server enforces it. | Callers can reach tools outside the list. | A list of all tools is not a list per agent. If the server has a tool filter, name it in the note. |
| MCP02-2 | repo | Every tool in read-only mode reaches read operations only, and no argument picks the operation. | An argument can change the method, statement, path or command into a write. | Tool annotations such as `readOnlyHint` are claims. Follow the call to the sink. This is a static answer. Say that no write was attempted. "Not applicable" if there is no read-only mode or claim. |
| MCP02-3 | repo | Changing scopes needs a new login. | A tool, route or stored setting lets a user widen their own scopes. | "Not applicable" when no user scopes exist. |
| MCP02-4 | repo, config | Each such tool waits for a person before it acts. | A tool sends, deletes, pays or changes access with no such step. | A `confirm: true` argument is filled in by the model, so it does not count. Client approval prompts depend on client settings. "Not applicable" when no tool changes state. |

## MCP05 Command injection and execution

| ID | Source | Pass | Fail | Watch for |
| --- | --- | --- | --- | --- |
| MCP05-1 | repo | Every string argument was followed to its sink, and each sink uses an argument list, bound parameters or proper encoding. | An argument is joined into a shell, code or SQL string. | Arguments that start with `-` and become options. URL paths built from arguments. List the search patterns you used. |
| MCP05-2 | repo | The path is resolved with symbolic links followed, then compared with the allowed root. | The check runs before the links are resolved, uses a string prefix, or is missing. | "Not applicable" when no tool argument is a path. |
| MCP05-3 | repo | Files from the working directory or a user's repository cannot change what the server runs or where it connects. | The server loads settings, hooks, plugins or env files from such a place and acts on them. | Look at start-up code too. |
| MCP05-4 | repo, owner | The image runs as a non-root user and no host credentials are mounted. | The image runs as root, or the docs mount the home directory, the Docker socket or credential folders. | A server started with `npx` or `uvx` runs with the user's own rights. That mode is "cannot tell" unless a sandbox is shown. |

## MCP03 Tool poisoning

| ID | Source | Pass | Fail | Watch for |
| --- | --- | --- | --- | --- |
| MCP03-1 | owner | A record shows that a person reviewed the tools. | | You are not that person. Still read each description, and note text that gives the model orders unrelated to the tool. |
| MCP03-2 | owner, config | A hash, snapshot or gateway rule detects a change and blocks the tool. | | A snapshot test in the server's own repo helps the maintainer. It does not protect the person who installs it. |
| MCP03-3 | config | The client separates tools by server, or every name is unique across the configured servers. | Two configured servers offer the same tool name and the client does not separate them. | One repo alone cannot answer this. Note whether the names carry a prefix. |

## MCP06 Prompt injection through context

| ID | Source | Pass | Fail | Watch for |
| --- | --- | --- | --- | --- |
| MCP06-1 | owner | Results of an injection test are given. | Test results show that the agent followed planted text. | A static read cannot pass this. In the note, name the tools that return text which other people can write. |
| MCP06-2 | config, owner | One of the three parts is missing across all servers the agent uses. | The given config holds all three: untrusted text, private data, a way out. | Look at all configured servers together, not only this one. With one repo, name the parts it adds. |
| MCP06-3 | owner | The client blocks remote images and links with data, and there is proof. | | This is a property of the client. A server repo alone cannot answer it, unless the server renders output itself. |

## MCP10 Context injection and over-sharing

| ID | Source | Pass | Fail | Watch for |
| --- | --- | --- | --- | --- |
| MCP10-1 | repo | Every read and delete of stored data has the user or tenant in its key. | A shared store or cache has no such key. | In-process caches count. "Not applicable" when nothing is kept between users. |
| MCP10-2 | repo | Tools return named fields. | A tool returns the whole upstream record, by default or when the model asks for it. | An argument that asks for the raw record is chosen by the model. |
| MCP10-3 | repo | Session state is kept per session, and a session is tied to its caller. | State is shared across sessions, or a caller can attach to another caller's session. | A random session ID without a link to the caller. Write that down if all callers share one token. |

## MCP08 Lack of audit and telemetry

| ID | Source | Pass | Fail | Watch for |
| --- | --- | --- | --- | --- |
| MCP08-1 | repo | The log entry for a tool call has the caller, tool, arguments with secrets removed, result status and approver. | One of these is missing from the code that logs calls. | For a stdio server the caller is the local user. Name the missing fields. |
| MCP08-2 | owner, repo | Logs are sent to a store that the server process cannot change. | The server writes logs only to files that it can edit. | Logs on stdout or stderr go wherever the operator sends them. That is "cannot tell". |
| MCP08-3 | owner | An alert rule or a review record exists. | | |
