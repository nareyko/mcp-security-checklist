---
description: Fill in the 36-point MCP security checklist for a server repository or a client MCP configuration
argument-hint: "[path to MCP server repo] [path to client MCP config]"
disable-model-invocation: true
allowed-tools: Skill(arviser-mcp-checklist:mcp-security-checklist)
---

Use the Skill tool to run `arviser-mcp-checklist:mcp-security-checklist` with these arguments:

$ARGUMENTS

If the arguments are empty, pass the current project directory as the server repository.
Do not read the target files yourself. The skill does that in its own agent, which reads the files and writes one report file.
When it finishes, show the user the summary, the fails and the path of the report file.
Keep the sentence that says the result is a checklist aid, not a security review.
