# Connect your AI to TandemClick

TandemClick is an MCP server. Local clients start it as a program on your computer (stdio); claude.ai and ChatGPT reach it through the web bridge at `https://tandemclick.com/mcp`.

## Automatic setup (recommended)

Open TandemClick. On the Mac, the setup asks for Accessibility and Screen Recording first; Windows has no such switch. Then, under **Where do you use AI?**, choose **An app on this Mac** (on Windows: **An app on this PC**) and click **Connect automatically**. TandemClick looks for these clients and adds itself to each one it finds:

| Client | Mac | Windows |
| --- | --- | --- |
| Claude Code | `claude mcp add --scope user` | `claude mcp add --scope user` |
| Claude Desktop | `claude_desktop_config.json` | `claude_desktop_config.json` |
| Codex | `~/.codex/config.toml` | `%USERPROFILE%\.codex\config.toml` |
| Cursor | `~/.cursor/mcp.json` | `%USERPROFILE%\.cursor\mcp.json` |
| VS Code | user `mcp.json` | user `mcp.json` |

Only the entry named `tandemclick` is added or replaced (an entry from before the rename, named `shadowcursor`, is renamed, and an entry for the remote endpoint `https://tandemclick.com/mcp`, as VS Code adds it from the GitHub MCP Registry, is removed, so a client never has two), and the previous version of every changed file is kept as a backup. Start a new session of your agent afterwards so it loads the tools. Clients that are not installed are listed as such; nothing is created for them.

On the Mac, run TandemClick from the Applications folder, not from the opened DMG: a read-only disk image cannot give your agent a lasting path to the server.

## Manual setup

For any client that starts MCP servers over stdio, open TandemClick and choose **Set up manually** (Windows: **Set up by hand**). The app shows the exact command for this computer. With the default install locations it is:

- **Mac:** `/Applications/TandemClick.app/Contents/MacOS/TandemClick mcp`
- **Windows:** `%LOCALAPPDATA%\TandemClick\tandemclick-cli.exe mcp`

Use the app's copy if it differs. The entry per client:

**Claude Code** (Terminal):

```sh
claude mcp add --scope user tandemclick -- /Applications/TandemClick.app/Contents/MacOS/TandemClick mcp
```

**Codex** (`~/.codex/config.toml`):

```toml
[mcp_servers.tandemclick]
command = "/Applications/TandemClick.app/Contents/MacOS/TandemClick"
args = ["mcp"]
```

**Claude Desktop, Cursor, Windsurf, Cline and other clients with an `mcpServers` file:**

```json
{
  "mcpServers": {
    "tandemclick": {
      "command": "/Applications/TandemClick.app/Contents/MacOS/TandemClick",
      "args": ["mcp"]
    }
  }
}
```

**VS Code** (user `mcp.json`):

```json
{
  "servers": {
    "tandemclick": {
      "type": "stdio",
      "command": "/Applications/TandemClick.app/Contents/MacOS/TandemClick",
      "args": ["mcp"]
    }
  }
}
```

**opencode** (version 2, in your project folder; add `--global` after `tandemclick` for all projects):

```
opencode mcp add tandemclick -- /Applications/TandemClick.app/Contents/MacOS/TandemClick mcp
opencode mcp list
```

By default opencode uses MCP tools without asking. Add a permission rule for `tandemclick_*` with the effect `ask` to approve each action. Tested with opencode 2.7.0 on macOS: https://tandemclick.com/guides/opencode-computer-use/

**Gemini CLI, Zed, GitHub Copilot CLI:** add a local (stdio) server named `tandemclick` with the command above and the single argument `mcp`, in the format of the client's own MCP settings.

The server needs TandemClick's setup to have run once on this computer (permissions on the Mac, trial or license). Every MCP connection is its own agent with its own cursor, keyboard and clipboard, so several clients and sessions can work at the same time.

## Claude and ChatGPT in the browser

See [web-bridge.md](web-bridge.md).

## Claude plugin

The plugin in [plugins/tandemclick](../plugins/tandemclick) bundles a skill that teaches Claude the TandemClick workflow and a reference to the web connector. In Claude Code:

```
/plugin install tandemclick --marketplace tandemclick/tandemclick
```

In Claude Code, the local connection from the app is faster than the web connector because calls do not leave your computer. If you already connected TandemClick locally, the plugin's skill works with that connection as well; you can leave the plugin's web connector unauthenticated or turn it off with `/mcp`.

## Check that it works

In a new session, ask your agent:

> Use TandemClick to list my open apps.

It should call `list_apps` and answer with your running apps. If the tools are missing, start a new session; if the agent reports that TandemClick is not running, open the app once. More in [troubleshooting.md](troubleshooting.md).
