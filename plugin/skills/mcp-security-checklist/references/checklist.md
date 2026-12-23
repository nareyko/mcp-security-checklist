# The 36 checks

Source: MCP server security checklist by Arviser Sp. z o.o., MIT licence (see LICENSE in the plugin root).
https://github.com/nareyko/mcp-security-checklist
The source of truth is CHECKLIST.md in that repository. Change it there first, then here. scripts/check-checklist.py in that repository fails if the two differ.
Groups follow the OWASP MCP Top 10 (2025 edition, beta): https://owasp.org/www-project-mcp-top-10/

The wording of each check is copied unchanged. The only edit is the ID in place of the empty checkbox.
The intro and closing sections of the source are left out.
Links point to background reading for people. Do not open them during an audit.
Some checks describe a live test, such as "send a write through a read tool". Never run these tests. Use the static method in audit-guide.md.

## MCP09 Shadow MCP servers

- **MCP09-1** There is a list of every MCP server that agents, developers and CI jobs run, with owner, version and how it starts.
- **MCP09-2** Each entry says whether the server is reached over stdio or HTTP, and on which address.
- **MCP09-3** A new server needs a named person to approve it, and the list changes when they do.

## MCP04 Supply chain and dependency tampering

- **MCP04-1** Every server is installed at a pinned version. A bare `uvx name` or `npx name` fails this check, because the version that runs is the one cached or the newest. A real case: [mcp-server-git](https://arviser.com/library/notes/mcp-server-git-2026-12-5-ghsa-3r4g).
- **MCP04-2** The server's package name matches the project you meant to install, checked against the project's own repository.
- **MCP04-3** You read the project's security advisories on a schedule, for example on the [AI vulnerability board](https://arviser.com/ai-vulnerability-board), where each watched project has its own Atom feed.
- **MCP04-4** A lockfile or hash pins the server's dependencies when it is built into an image.

## MCP07 Insufficient authentication and authorization

- **MCP07-1** An HTTP server rejects a request with no credentials on every route, including health, metrics, management and "list tools" routes. A real case: [LiteLLM /public/mcp_hub](https://arviser.com/library/tests/litellm-public-mcp-hub-ghsa-28j3).
- **MCP07-2** A local HTTP server checks the `Host` and `Origin` headers, so a web page cannot reach it through DNS rebinding, and it checks the real connection, not a header the caller sets. A real case: [Jupyter MCP Server](https://arviser.com/library/notes/jupyter-mcp-server-ghsa-f8rf).
- **MCP07-3** The server binds to the loopback interface unless it must be reached from elsewhere. If it binds to all interfaces, a firewall or proxy rule limits who connects.
- **MCP07-4** The server checks the caller's rights for every tool call, not only at login.
- **MCP07-5** A reverse proxy in front of the server does not add trust: a request that arrives through it carries no more rights than a direct one.

## MCP01 Token mismanagement and secret exposure

- **MCP01-1** The server holds the narrowest token that does its job, and the token expires.
- **MCP01-2** Tokens and keys are absent from tool results, logs, traces and error messages. Search a day of logs for the token prefix. A real case: [Braintrust tracing](https://arviser.com/library/notes/braintrust-instrumentation-leak-ghsa-h8xp).
- **MCP01-3** An OAuth client checks which authorization server it is told to use before it sends credentials. A real case: [MCP Python SDK OAuth](https://arviser.com/guides/mcp-python-sdk-oauth-cve-2026-115563).
- **MCP01-4** Secrets reach the server through the environment or a secret store, not through the client config file in a repository.

## MCP02 Privilege escalation through scope creep

- **MCP02-1** The list of tools each agent may call is written down, and the server refuses calls outside it.
- **MCP02-2** A "read-only" mode still holds when the caller controls the arguments. Send a write through a read tool and see whether it lands. A real case: [read-only mode that writes](https://arviser.com/library/patterns/read-only-mode-that-writes).
- **MCP02-3** A user cannot change their own tool scopes without re-authenticating. A real case: [Nextcloud MCP Server](https://arviser.com/library/notes/nextcloud-mcp-server-ghsa-x88r).
- **MCP02-4** A tool that sends, deletes, pays or changes access needs a confirmation from a person, not from the model.

## MCP05 Command injection and execution

- **MCP05-1** No tool argument reaches a shell, an interpreter or a SQL string unescaped. Try `;`, `$(...)`, backticks and quotes in every string argument. A real case: [mcp-server-git and Git LFS](https://arviser.com/library/notes/mcp-server-git-lfs-ghsa-6663).
- **MCP05-2** File paths from a tool call are resolved and compared with the allowed directory, and symbolic links are followed before the check, not after.
- **MCP05-3** Repository and config content that the server reads, such as hooks, filters and build files, is treated as untrusted. A real case: [CircleCI MCP Server](https://arviser.com/library/notes/circleci-mcp-server-ghsa-m9x7).
- **MCP05-4** The server runs as a user with no rights it does not need, in a container or sandbox where it can, with no access to the host's credentials.

## MCP03 Tool poisoning

- **MCP03-1** Tool names, descriptions and schemas are reviewed by a person before a server is approved, because the model reads them as instructions.
- **MCP03-2** A change to a tool's description or schema after approval is detected and needs a new approval.
- **MCP03-3** Two servers that offer a tool with the same name cannot shadow each other.

## MCP06 Prompt injection through context

- **MCP06-1** Text from a tool result, a document, a web page or a repository is treated as data. Plant an instruction in each source your agent reads, and check that the agent does not follow it. Our [injection canary test](https://arviser.com/library/tests/t03-injection-canary) has five cases and a file to run.
- **MCP06-2** An agent that reads untrusted text and holds private data has no way to send data out. If all three are present together, remove one. See the [lethal trifecta](https://arviser.com/guides/lethal-trifecta).
- **MCP06-3** The agent's output cannot load a remote image or link with data in the URL. See [markdown image exfiltration](https://arviser.com/guides/markdown-image-exfiltration).

## MCP10 Context injection and over-sharing

- **MCP10-1** Memory, indexes and caches are scoped per user or tenant, and the scope is part of every read and every delete. A real case: [CrewAI and AG2](https://arviser.com/library/notes/crewai-ag2-ghsa-wp6h-whf5).
- **MCP10-2** A tool returns only the fields the task needs, not the whole record.
- **MCP10-3** One user's tool results do not enter another user's conversation. See [cross-tenant retrieval](https://arviser.com/guides/cross-tenant-retrieval).

## MCP08 Lack of audit and telemetry

- **MCP08-1** Every tool call is logged with the caller, the tool, the arguments with secrets removed, the result status and who approved it.
- **MCP08-2** Logs go somewhere the server's own process cannot edit.
- **MCP08-3** Someone looks at the logs: there is an alert for a denied call, a burst of calls or a call to a tool that is rarely used.
