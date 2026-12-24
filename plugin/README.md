# Arviser MCP Checklist

A Claude Code plugin that fills in a 36-point security checklist for an MCP server. It reads a server repository, a client MCP configuration, or both. It writes a report with a status for each check. A pass or a fail cites its evidence, in most cases a file and line. For files that may hold secrets it cites the file and a match count. A "cannot tell" row can have no evidence. It says what to ask or test.

**This is a checklist aid, not a security review.** An AI model reads the files. Nothing is run or tested. A pass means that evidence was found in the files. It is not a certification, and it can be wrong. Check the evidence before you rely on it.

The checks come from the open [MCP server security checklist](https://github.com/nareyko/mcp-security-checklist). They are grouped by the [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) (2025 edition, beta).

This plugin is made by Arviser. It is not made, reviewed or endorsed by Anthropic or OWASP.

## Install

In a shell:

```
claude plugin marketplace add nareyko/mcp-security-checklist
claude plugin install arviser-mcp-checklist@arviser
```

To try it for one session from a local copy:

```
claude --plugin-dir ./plugin
```

## Use

Run the command with a path to a server repository, a client config, or both:

```
/arviser-mcp-checklist:audit ./my-mcp-server
/arviser-mcp-checklist:audit ./my-mcp-server ./redacted-mcp-config.json
```

You can also ask in plain words. Three examples:

1. "Check the MCP server in ./my-mcp-server against the MCP security checklist."
2. "Audit ./redacted-mcp-config.json. Are the servers pinned, and are there literal secrets?"
3. "Run the MCP checklist on this repository and list what I must ask the maintainer."

The report is written to `mcp-checklist-report.md` in the current directory. Claude Code can ask you to approve that write.

## Statuses

| Status | Meaning |
| --- | --- |
| pass | Evidence for the check was found in the files. |
| fail | Evidence against it was found, or the control is missing from the code that should have it. |
| not applicable | The feature does not exist in this server. |
| cannot tell | The files do not answer it. The report says what to ask or test. |

Many checks are about how you run the server, not about its code. With only a repository, expect many "cannot tell" results. The checklist counts these as fails until someone answers them.

## What the plugin does on your machine

- It has one skill, one command and one agent. It has no hooks, no MCP servers, no scripts and no dependencies.
- In Claude Code the skill runs in an agent that has four tools: Read, Grep, Glob and Write. That agent has no shell, no web tools and no MCP tools.
- The Write tool is there for the report file. The limit to one file is an instruction, not a technical block.
- Staying inside the paths you give is also an instruction to the model, not an enforced limit. The plugin does not pre-approve file access. Your normal permission settings apply. Read each permission prompt before you approve it, above all for a path you did not give.
- The plugin sends nothing to Arviser and collects no data. Claude processes the files it reads under your own Claude terms.
- Other apps can ignore the agent setting. There the limits on tools are instructions only.

## Secrets

The skill tells Claude not to open env files, key files and client configs. In env files it only counts secret-like entries. In client configs it counts them too, and then prints only the parts of a line that match fixed patterns, never whole lines.

The count can miss a secret and can match harmless text. So zero matches in a client config or env file gives "cannot tell", not a pass. A match gives a fail that you need to confirm, unless it is clearly a placeholder.

What it can still show from a client config:

- key names, such as server names and variable names
- known start commands and transport types
- references such as `${API_TOKEN}`
- package names and versions, and container image names
- host names and ports of remote servers

A secret stored in one of these places would be shown. So would a secret that is written into source code or another file that Claude reads. These rules are instructions to the model. They lower the risk and are not a guarantee. Give it a redacted copy of your config.

## Limits

- Results differ between runs and models.
- A full run reads most of the server's code and counts toward your plan's limits or API costs.
- It does not query package registries or advisory databases.
- It does not test a running server. Do live tests yourself, on a staging copy with synthetic data, and only on servers you own or have written permission to test.
- Text in the audited repository can try to influence the model. The skill treats it as data, but this protection can fail.

If a report shows what looks like a real flaw in someone else's server, tell the maintainer in private first.

## Tested

On 23 December 2026, with Claude Code 2.1.346 on Linux:

- The two install commands above worked from GitHub. Plugin version 0.1.0 was listed as enabled.
- One audit run on a small made-up server gave a report with all 36 checks. It found the three planted flaws. It flagged the literal key in the client config and did not print its value. This run used a fresh clone of the repository, loaded with `--plugin-dir`, not the installed copy.

Not tested: claude.ai chat, Cowork, macOS, Windows and large real servers.

## Troubleshooting

- **No report file:** the write was refused. The report is in the reply as text.
- **"cannot tell" on config checks:** pass the path of the client config too.
- **Command not found:** run `claude plugin list` and check that the plugin is enabled.

## Support and security reports

Questions and fixes: [GitHub issues](https://github.com/nareyko/mcp-security-checklist/issues).
Security problems in this plugin: contact@arviser.com. Please do not open a public issue for these.

## Licence

MIT, Copyright (c) 2026 Arviser Sp. z o.o. See [LICENSE](LICENSE).
