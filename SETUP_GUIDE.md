# Claude Configuration Setup Guide

This guide will help you configure Claude Desktop, set up MCP servers, and create project-specific configurations for the Social-project.

---

## Table of Contents

1. [Claude Desktop Configuration](#1-claude-desktop-configuration)
2. [MCP Server Setup](#2-mcp-server-setup)
3. [Project-Specific Configuration](#3-project-specific-configuration)
4. [Recommended MCP Servers for Django](#4-recommended-mcp-servers-for-django)
5. [Troubleshooting](#5-troubleshooting)

---

## 1. Claude Desktop Configuration

### Location of Configuration File

Find or create `claude_desktop_config.json` at:

**macOS:**
```bash
~/Library/Application Support/Claude/claude_desktop_config.json
```

**Windows:**
```
%APPDATA%\Claude\claude_desktop_config.json
```

**Linux:**
```bash
~/.config/Claude/claude_desktop_config.json
```

### Step 1: Create the Configuration File

If the file doesn't exist, create it:

```bash
# macOS/Linux
mkdir -p ~/Library/Application\ Support/Claude
touch ~/Library/Application\ Support/Claude/claude_desktop_config.json

# Or on Linux
mkdir -p ~/.config/Claude
touch ~/.config/Claude/claude_desktop_config.json
```

### Step 2: Add Basic Configuration

Copy the contents from `claude_desktop_config.example.json` in this repository to your `claude_desktop_config.json` file.

### Step 3: Configure Your Credentials

Replace the placeholder values with your actual credentials:

- `<YOUR_GITHUB_TOKEN>` - Your GitHub Personal Access Token
- `<YOUR_ID>`, `<YOUR_SECRET>`, `<YOUR_TOKEN>` - Your TickTick credentials
- `<YOUR_BRAVE_API_KEY>` - Your Brave Search API key

### Step 4: Restart Claude Desktop

After saving the configuration, restart Claude Desktop to apply changes.

---

## 2. MCP Server Setup

### What are MCP Servers?

MCP (Model Context Protocol) servers extend Claude's capabilities by providing:
- Access to external tools and services
- Database connections
- File system access
- API integrations
- Custom functionality

### Installing MCP Servers

MCP servers are installed automatically via `npx` when Claude Desktop starts. The configuration file specifies which servers to load.

### Verifying Installation

1. Open Claude Desktop
2. Start a new conversation
3. Check for available tools (you should see tools from your configured MCP servers)

---

## 3. Project-Specific Configuration

### .claude Directory

This project includes a `.claude/` directory with project-specific settings:

```
.claude/
└── config.json          # Project preferences and conventions
```

### What's in .claude/config.json?

```json
{
  "project": {
    "name": "Social-project",
    "type": "django",
    "description": "Django-based social media platform",
    "python_version": "3.9"
  },
  "development": {
    "auto_reload": true,
    "debug_mode": true,
    "test_on_save": false
  },
  "conventions": {
    "max_line_length": 100,
    "indent_style": "spaces",
    "indent_size": 4
  }
}
```

This helps Claude understand your project structure and preferences.

---

## 4. Recommended MCP Servers for Django

### Essential Servers

#### 1. **Filesystem Server** (Essential)
```json
"filesystem": {
  "command": "npx",
  "args": ["-y", "@modelcontextprotocol/server-filesystem", "/home/user/Social-project"]
}
```
- Provides file access to your project
- Required for reading/writing code

#### 2. **GitHub Server** (Highly Recommended)
```json
"github": {
  "command": "npx",
  "args": ["-y", "@modelcontextprotocol/server-github"],
  "env": {
    "GITHUB_PERSONAL_ACCESS_TOKEN": "your_token"
  }
}
```
- Manage issues and pull requests
- View repository information
- Create and update issues

**Setup:**
1. Go to https://github.com/settings/tokens
2. Create a token with `repo` scope
3. Add it to your configuration

#### 3. **PostgreSQL Server** (Production Database)
```json
"postgres": {
  "command": "npx",
  "args": ["-y", "@modelcontextprotocol/server-postgres"],
  "env": {
    "POSTGRES_CONNECTION_STRING": "postgresql://user:password@localhost:5432/social_project_db"
  }
}
```
- Query your production database
- Inspect table structures
- Debug database issues

**Setup:**
1. Install PostgreSQL locally
2. Create database: `createdb social_project_db`
3. Update connection string with your credentials

#### 4. **Git Server** (Version Control)
```json
"git": {
  "command": "npx",
  "args": ["-y", "@modelcontextprotocol/server-git"]
}
```
- Advanced git operations
- Repository analysis
- Commit history inspection

### Optional but Useful Servers

#### 5. **Brave Search** (Documentation Lookup)
```json
"brave-search": {
  "command": "npx",
  "args": ["-y", "@modelcontextprotocol/server-brave-search"],
  "env": {
    "BRAVE_API_KEY": "your_api_key"
  }
}
```
- Search for Django documentation
- Find solutions to errors
- Look up best practices

**Setup:**
1. Get API key from https://brave.com/search/api/
2. Free tier: 2,000 queries/month

#### 6. **TickTick** (Task Management)
```json
"ticktick": {
  "command": "npx",
  "args": ["-y", "@alexarevalo.ai/mcp-server-ticktick"],
  "env": {
    "TICKTICK_CLIENT_ID": "your_id",
    "TICKTICK_CLIENT_SECRET": "your_secret",
    "TICKTICK_ACCESS_TOKEN": "your_token"
  }
}
```
- Create tasks from conversations
- Track development progress
- Manage project todos

#### 7. **Sequential Thinking** (Complex Problems)
```json
"sequential-thinking": {
  "command": "npx",
  "args": ["-y", "@modelcontextprotocol/server-sequential-thinking"]
}
```
- Enhanced reasoning for architecture decisions
- Step-by-step problem solving
- Better planning for complex features

### Other Useful MCP Servers

- **@modelcontextprotocol/server-sqlite** - For development with SQLite
- **@modelcontextprotocol/server-docker** - Docker container management
- **@modelcontextprotocol/server-slack** - Team notifications
- **@modelcontextprotocol/server-sentry** - Error tracking integration

---

## 5. Troubleshooting

### MCP Server Not Loading

**Problem:** MCP server doesn't appear in Claude Desktop

**Solutions:**
1. Check the configuration file syntax (must be valid JSON)
2. Restart Claude Desktop completely
3. Check Claude Desktop logs:
   - macOS: `~/Library/Logs/Claude/`
   - Windows: `%APPDATA%\Claude\logs\`
   - Linux: `~/.config/Claude/logs/`

### Permission Errors

**Problem:** "Permission denied" when accessing files

**Solution:**
```json
"allowedDirectories": [
  "/home/user/Social-project",
  "/home/user/another-project"
]
```
Add directories to the allowed list in configuration.

### GitHub Token Issues

**Problem:** GitHub MCP server authentication fails

**Solutions:**
1. Verify token has correct scopes (needs `repo` at minimum)
2. Check token hasn't expired
3. Regenerate token if necessary

### PostgreSQL Connection Failed

**Problem:** Can't connect to PostgreSQL database

**Solutions:**
1. Verify PostgreSQL is running: `pg_isready`
2. Check connection string format
3. Ensure database exists: `psql -l`
4. Test connection: `psql postgresql://user:password@localhost:5432/dbname`

### NPX/Node.js Issues

**Problem:** MCP servers fail to start

**Solutions:**
1. Install Node.js: https://nodejs.org/
2. Verify installation: `node --version` and `npx --version`
3. Clear npx cache: `npx clear-npx-cache`

---

## Complete Example Configuration

Here's a minimal but powerful configuration for Django development:

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/home/user/Social-project"]
    },
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "ghp_xxxxxxxxxxxx"
      }
    },
    "git": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-git"]
    },
    "postgres": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-postgres"],
      "env": {
        "POSTGRES_CONNECTION_STRING": "postgresql://postgres:password@localhost:5432/social_project_db"
      }
    }
  }
}
```

---

## Next Steps

After completing this setup:

1. ✅ Configure Claude Desktop with MCP servers
2. ✅ Set up GitHub token for repository integration
3. ✅ Install PostgreSQL for production-like development
4. ✅ Test the configuration by asking Claude to help with Django tasks
5. ✅ Review `.claude/config.json` and adjust to your preferences
6. ✅ Read `CLAUDE.md` for project-specific conventions

---

## Resources

- [MCP Official Documentation](https://modelcontextprotocol.io/)
- [Claude Desktop User Guide](https://support.anthropic.com/)
- [Available MCP Servers](https://github.com/modelcontextprotocol/servers)
- [Django Documentation](https://docs.djangoproject.com/)

---

**Need Help?**

If you encounter issues with this setup, check:
1. Claude Desktop logs for error messages
2. Verify all credentials are correct
3. Ensure Node.js and npx are properly installed
4. Test each MCP server individually

For project-specific help, refer to `CLAUDE.md` in this repository.
