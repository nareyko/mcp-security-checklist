# MCP server security checklist

36 checks for an MCP server and the client configuration that starts it, grouped by the ten items of the
[OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) (2025 edition, beta).

- [CHECKLIST.md](CHECKLIST.md): the list, with a pass or fail test for each check.
- Web version with links to real cases: https://arviser.com/guides/mcp-security-checklist
- Public advisories for MCP software, counted: https://arviser.com/guides/mcp-vulnerability-statistics

A pass is not a certification and does not replace a review. Maintained by [Arviser](https://arviser.com/about).
Issues and pull requests that fix a check or add a missing one are welcome.

## Use as a Claude Code plugin

This repository is also a Claude Code plugin marketplace with one plugin, `arviser-mcp-checklist`.
In a shell:

```
claude plugin marketplace add nareyko/mcp-security-checklist
claude plugin install arviser-mcp-checklist@arviser
```

Then, in a Claude Code session, give it a path to a server repository, a client config, or both:

```
/arviser-mcp-checklist:audit ./my-mcp-server ./redacted-mcp-config.json
```

What it does: Claude reads the files and writes `mcp-checklist-report.md` in the current directory.
Each of the 36 checks gets a status: pass, fail, not applicable or cannot tell. A pass or a fail cites its evidence.
A "cannot tell" row says what to ask or test.

What it does not do:

- It does not run the server or any other code, and it does not test a live server.
- It does not use the network to look things up. The agent has no shell and no web tools. Claude itself still
  processes the files it reads, under your own Claude terms. Nothing is sent to Arviser.
- It is not a security review by a person and not a certification. An AI model fills in the list and can be wrong.
  Check the evidence.

Limits:

- Results differ between runs and models.
- Many checks are about how you run the server. With only a repository, expect many "cannot tell" results.
- The agent can write files, because it has to write the report. The limit to one file is an instruction, not a
  technical block.
- Staying inside the paths you give is also an instruction to the model, not an enforced limit. Read each
  permission prompt before you approve it.
- Text in the audited files can try to influence the model. The plugin treats it as data, but this can fail.
- Use a redacted copy of your client config. The plugin tries not to print secrets, but this is not guaranteed.

Tested on 23 December 2026 with Claude Code 2.1.346 on Linux:

- The two install commands above worked from GitHub. Plugin version 0.1.0 was listed as enabled.
- One audit run on a small made-up server gave a report with all 36 checks. It found the three planted flaws. It
  flagged the literal key in the client config and did not print its value. This run used a fresh clone of this
  repository, loaded with `--plugin-dir`, not the installed copy.

Not tested: claude.ai chat, Cowork, macOS, Windows and large real servers.

More detail is in [plugin/README.md](plugin/README.md). For a review done by people, see
[MCP server security review](https://arviser.com/ai-security/mcp-servers).
Report security problems in the plugin to contact@arviser.com, not in a public issue.

For maintainers: the plugin holds a copy of the checks with an ID in place of each checkbox. After a change to
CHECKLIST.md, make the same change in the copy, raise `version` in `plugin/.claude-plugin/plugin.json`, and run
`python3 scripts/check-checklist.py`. It fails if the two lists differ.

Licence: MIT.
