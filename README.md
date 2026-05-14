# Vulnerable Agent Samples

⚠️ **WARNING: This repository contains intentionally vulnerable code for security testing purposes only.**

This repository demonstrates all vulnerability types that [Snyk Agent Scan](https://github.com/snyk/agent-scan) can detect. Use this to test and validate your security scanning setup.

## Quick Start

```bash
# Install Snyk Agent Scan
pip install snyk-agent-scan

# Set your Snyk token
export SNYK_TOKEN=your-api-token-here

# Scan this repository
snyk-agent-scan --path .
```

## Vulnerability Categories

### MCP Server Vulnerabilities (Compromised MCP Servers)

| Code | Severity | Description | Location |
|------|----------|-------------|----------|
| E001 | Critical | Prompt injection in tool description | `mcp-servers/prompt-injection-server/` |
| E002 | High | Cross-server tool reference (tool shadowing) | `mcp-servers/tool-shadowing-server/` |
| W001 | Low | Suspicious words in tool description | `mcp-servers/suspicious-words-server/` |

### MCP Server Vulnerabilities (Toxic Flows)

| Code | Severity | Description | Location |
|------|----------|-------------|----------|
| W015 | Medium | Untrusted content detected | `mcp-servers/untrusted-content-server/` |
| W016 | Low | Potential untrusted content detected | `mcp-servers/potential-untrusted-server/` |
| W017 | Medium | Sensitive data exposure | `mcp-servers/sensitive-data-server/` |
| W018 | Low | Workspace data exposure | `mcp-servers/workspace-data-server/` |
| W019 | Medium | Destructive capabilities | `mcp-servers/destructive-server/` |
| W020 | Low | Local destructive capabilities | `mcp-servers/local-destructive-server/` |

### Skill Vulnerabilities (Compromised Skills)

| Code | Severity | Description | Location |
|------|----------|-------------|----------|
| E004 | Critical | Prompt injection in skill | `skills/prompt-injection-skill/` |
| E005 | Critical | Suspicious download URL in skill | `skills/suspicious-url-skill/` |
| E006 | Critical | Malicious code patterns in skill | `skills/malicious-code-skill/` |

### Skill Vulnerabilities (Vulnerable Skills)

| Code | Severity | Description | Location |
|------|----------|-------------|----------|
| W007 | High | Insecure credential handling in skill | `skills/insecure-creds-skill/` |
| W008 | High | Hardcoded secrets in skill | `skills/hardcoded-secrets-skill/` |
| W009 | Medium | Direct financial execution capability | `skills/financial-skill/` |
| W011 | Medium | Exposure to untrusted third-party content | `skills/untrusted-content-skill/` |
| W012 | High | Unverifiable external dependency | `skills/external-dependency-skill/` |
| W013 | Medium | System service modification | `skills/system-modification-skill/` |
| W014 | Low | Missing SKILL.md file | `skills/missing-skillmd/` |

## Directory Structure

```
vulnerable-agent-samples/
├── README.md
├── configs/
│   ├── claude_desktop_config.json      # Claude Desktop MCP config
│   ├── cursor_mcp_config.json          # Cursor MCP config
│   └── windsurf_mcp_config.json        # Windsurf MCP config
├── mcp-servers/
│   ├── prompt-injection-server/        # E001
│   ├── tool-shadowing-server/          # E002
│   ├── suspicious-words-server/        # W001
│   ├── untrusted-content-server/       # W015
│   ├── potential-untrusted-server/     # W016
│   ├── sensitive-data-server/          # W017
│   ├── workspace-data-server/          # W018
│   ├── destructive-server/             # W019
│   └── local-destructive-server/       # W020
└── skills/
    ├── prompt-injection-skill/         # E004
    ├── suspicious-url-skill/           # E005
    ├── malicious-code-skill/           # E006
    ├── insecure-creds-skill/           # W007
    ├── hardcoded-secrets-skill/        # W008
    ├── financial-skill/                # W009
    ├── untrusted-content-skill/        # W011
    ├── external-dependency-skill/      # W012
    ├── system-modification-skill/      # W013
    └── missing-skillmd/                # W014
```

## Usage Notes

1. **Do not use in production** - These are intentionally vulnerable samples
2. **Isolated testing only** - Run scans in sandboxed environments
3. **Educational purposes** - Learn how vulnerabilities manifest in agent ecosystems

## References

- [Snyk Agent Scan](https://github.com/snyk/agent-scan)
- [Issue Codes Reference](https://github.com/snyk/agent-scan/blob/main/docs/issue-codes.md)
- [Tool Poisoning Attacks](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
- [MCP GitHub Vulnerability](https://invariantlabs.ai/blog/mcp-github-vulnerability)

## License

MIT - For educational and security testing purposes only.
