# TandemClick (formerly ShadowCursor)

TandemClick is a Mac app (Windows version in beta) that gives AI agents their own cursor, keyboard and clipboard, so they operate your apps in background windows, several agents at once. It is a local MCP server for Claude Code, Codex, Cursor, VS Code and any MCP client, and it connects Claude and ChatGPT in the browser through a remote MCP endpoint.

[![Real recording: you minimize your note, and behind it four agents are already at work, each with its own cursor](media/demo.gif)](https://tandemclick.com/media/hero.mp4)

*Real recording, not a mockup. Four agents work at the same time: one fills a spreadsheet, one adds calendar events, one looks up an article in Safari, one signs a document in Preview. [Watch it as video](https://tandemclick.com/media/hero.mp4).*

**[Download](https://tandemclick.com/download/)** · 7 days free, no card needed · [tandemclick.com](https://tandemclick.com/)

This repository holds the documentation, the issue tracker and the listing metadata for TandemClick. The app itself is closed source and is downloaded from [tandemclick.com/download](https://tandemclick.com/download/).

**Found TandemClick in VS Code's MCP server list, [GitHub's MCP Registry](https://github.com/mcp/com.tandemclick/tandemclick) or another directory?** That entry only reaches the app, so install TandemClick first. Then, in its setup, choose **An app on this Mac** (**An app on this PC** on Windows) and click **Connect automatically**: TandemClick replaces the directory's entry with its direct local connection, so no connection code is needed. Restart VS Code afterwards.

## What can agents do while you type?

With TandemClick 1.1.45, two agents filled their own fields correctly in 100 out of 100 trials. The front window received every one of the 5,951 characters sent to it. Across all three tasks, 300 of 300 finished and 298 passed every input check. [See the clipboard results and compare four tools](background-test/) or [read the test on the website](https://tandemclick.com/background-test/#typing).

## Can three AI models draw at the same time on one Mac?

Claude Opus 5.5, GPT-6.2 Astra and Gemini 4 Neon each drew a pelican riding a bicycle in a separate JS Paint window. All three used exactly 45 mouse actions. [See the three drawings and the recording](https://tandemclick.com/paint-test/) or [inspect the 135 actions and recompute the totals](paint-test/) offline.

## What every agent gets

- **Its own cursor**, drawn on screen in its color with a name tag, so you see which agent is doing what.
- **Its own keyboard.** What an agent types arrives in its window and nowhere else.
- **Its own clipboard.** Copy and paste inside an agent's work never touch your clipboard or another agent's.
- **Its own windows.** It works in background windows, also when your windows cover them. Screenshots show only the window it works in.
- **Input speed.** Agents work at full speed in native apps. On web pages, use the default typing rhythm or turn on **Faster** in the menu bar on Mac or the system tray on Windows. [See what changed](https://tandemclick.com/changelog/).

Several agents can work at the same time, each with its own cursor. Input goes to one app and one window only.

## Requirements

- **Mac:** macOS 15 Sequoia or later.
- **Windows (beta):** Windows 10 (version 1903 or later) or Windows 11, x64 or ARM64.
- An internet connection to start the trial and to check the subscription. TandemClick itself runs on your computer.

## Install

**Mac**

1. Download the DMG from [tandemclick.com/download](https://tandemclick.com/download/). It is signed and notarized.
2. Open the DMG, drag TandemClick into Applications and open it from there.
3. Allow the two macOS permissions the setup asks for: Accessibility (to click, type and scroll in apps) and Screen Recording (to see the windows the agent works in). If macOS later asks whether TandemClick may bypass the private window picker, choose Allow.
4. Under **Where do you use AI?**, choose **An app on this Mac**, then click **Connect automatically** (see below). For claude.ai or ChatGPT, choose Claude or ChatGPT instead (see [Claude and ChatGPT in the browser](#claude-and-chatgpt-in-the-browser)).

With Homebrew (Homebrew 7 asks you to trust a tap before it loads it):

```sh
brew tap tandemclick/tap
brew trust tandemclick/tap
brew install --cask tandemclick
```

**Windows (beta)**

1. Download the ZIP for x64 or ARM from [tandemclick.com/download](https://tandemclick.com/download/).
2. Right-click the ZIP, choose "Extract All" and open `TandemClick.exe` in the extracted folder. The beta is not code-signed yet, so SmartScreen asks once: click "More info", then "Run anyway".
3. Choose **Install for me**. No administrator rights are needed, and Windows has no permission switch to grant.

TandemClick updates itself from signed update feeds.

## Connect your AI

**Automatically.** The setup window finds Claude Code, Claude Desktop, Codex, Cursor and VS Code and adds TandemClick to each one it finds with one click. It adds a single MCP server named `tandemclick` (an entry from before the rename, named `shadowcursor`, becomes `tandemclick`, and an entry for the remote endpoint `https://tandemclick.com/mcp`, as a registry adds it, is replaced by it) and changes nothing else in their settings; a backup of every changed file is kept. Start a new session of your agent afterwards so it loads the tools.

**By hand.** For any other client that starts MCP servers over stdio (opencode, Gemini CLI, Zed, GitHub Copilot CLI and others), open TandemClick and choose **Set up manually**. It shows the exact command for this computer to paste into your client. [docs/connect.md](docs/connect.md) lists the entry for each client.

**Claude and ChatGPT in the browser.** See [the web bridge](#claude-and-chatgpt-in-the-browser) below.

**Claude plugin.** The [TandemClick plugin](plugins/tandemclick) adds a skill that teaches Claude how to work with the tools, plus the web connector. In Claude Code:

```
/plugin install tandemclick --marketplace tandemclick/tandemclick
```

Then try a first task in a new session, for example:

> Use TandemClick to open the calendar and add a meeting tomorrow at 10.

## Tools

| Tool | What it does |
| --- | --- |
| `list_apps` | Lists running apps and their windows, and marks the app you are working in. |
| `launch_app` | Starts an app, or opens a file or URL with it, in the background. |
| `get_app_state` | Screenshot of one window plus its accessibility elements with indexes. |
| `click` | Clicks an element or a pixel: left, right or middle, single to triple, with modifier keys, long press, or a menu item to choose. |
| `hover` | Moves the agent's cursor over an element to reveal hover menus or tooltips. |
| `drag` | Presses, moves and releases: sliders, canvases, selections, reordering, pen strokes such as signatures. |
| `scroll` | Scrolls at an element, a pixel or the window center. |
| `type_text` | Types text into the focused element. |
| `press_key` | Presses a key or a chord such as `cmd+s`. |
| `set_value` | Sets a field, slider, stepper, checkbox, switch or dropdown directly. |
| `select_text` | Selects text in an editable element, or puts the caret before or after it. |
| `perform_secondary_action` | Runs an accessibility action of an element, such as ShowMenu, Increment or Confirm. |
| `select_menu_item` | Chooses an item from the app's menu bar by path, such as `File > Export…`, while the app stays in the background. |
| `paste` | Inserts plain text at the selection without using the system clipboard. |

Every action returns the window's new state (screenshot and elements), so the agent sees the result without another call. Details and parameters: [docs/tools.md](docs/tools.md).

## Claude and ChatGPT in the browser

claude.ai and ChatGPT cannot start local programs, so they connect to the remote MCP endpoint `https://tandemclick.com/mcp`, which relays to the TandemClick app on your computer.

1. In TandemClick's setup, under **Where do you use AI?**, choose **Claude** or **ChatGPT**. This turns on **Allow ChatGPT and Claude in the browser** and shows each step with a picture.
2. For Claude, click **Open Claude**: Claude opens its "Add custom connector" dialog with `https://tandemclick.com/mcp` filled in; click Continue, Confirm and add, then Connect. In ChatGPT, add a custom MCP server under Plugins with the same URL and OAuth.
3. Claude or ChatGPT opens a page on tandemclick.com. Enter the connection code the app shows (valid 10 minutes, single use).

The app lists each connection with a Disconnect button. Your computer must be on with TandemClick running. Tool calls and results pass through tandemclick.com in memory only and are not stored. Which Claude and ChatGPT plans allow custom connectors, and how it works: [docs/web-bridge.md](docs/web-bridge.md).

## Pricing

7 days free with all features, no card needed. Then $12.99 per month or $69.99 per year (EUR 12.99 or EUR 69.99 in Germany), taxes included. One subscription covers up to 3 computers and any number of agents. There is no free tier.

## How it compares

Claude and Codex have their own computer use, and there are good open-source drivers. TandemClick is not the only way to let an agent use your apps; this is where it differs. Short version below, sources in [docs/comparison.md](docs/comparison.md).

| | TandemClick | Claude computer use | Codex computer use | Cua Driver, Peekaboo |
| --- | --- | --- | --- | --- |
| Clients | Any MCP client, plus claude.ai and ChatGPT in the browser | Claude Desktop, Cowork, Claude Code CLI | Codex and ChatGPT desktop app | Any MCP client |
| Background on the Mac | Yes | Yes, from macOS 15 | Yes | Cua Driver: yes. Peekaboo: some actions need foreground consent |
| Several agents at once | Yes, each with its own cursor, keyboard and clipboard | Claude Code CLI: one session at a time | Not documented | Cua Driver: own cursor per session, shared keyboard and focus |
| Own clipboard per agent | Yes | Not documented | Not documented | Cua Driver: no, it writes the system clipboard |
| Windows | Beta, background windows | Claude Desktop, background mode documented | Takes over the pointer and foreground | Cua Driver: yes |
| Price | $12.99/month or $69.99/year | Included in Claude plans that offer it | Included in ChatGPT plans that offer it | Free, MIT license |

Where the others are the better choice: built-in computer use needs nothing extra if your plan and client have it; Cua Driver and Peekaboo are free, open source and scriptable; Cua Driver can use inactive Chrome tabs.

### ChatGPT Skydive alternative

Which one fits depends on what you want to do:

- **Talk to your computer for free:** [Freefall](https://github.com/walidboulanouar/freefall) on Apple silicon Macs, or [Opensky](https://github.com/saadkamal/opensky) on macOS, Windows and Linux.
- **Let Claude, ChatGPT, Codex or Cursor work in other windows while you type, or run several agents at once:** TandemClick. It works with the AI plan you already have, has no weekly hour limit of its own and no voice control.
- **Use OpenAI's own assistant:** Skydive, included in ChatGPT Pro outside the EEA, the UK and Switzerland, and in Business Premium.

[Full comparison with limits, prices and regions](https://tandemclick.com/guides/skydive-alternative/) · [Windows test: a form filled behind Notepad while typing continues in front](https://tandemclick.com/guides/skydive-alternative/#windows)

## Limits

- Minimized and hidden windows cannot be seen or operated.
- System drag and drop of files, tabs or text follows the real mouse, so TandemClick cancels such drags instead of dropping. Sliders, canvases, selection rectangles and signatures work.
- Hover without a pressed button works in Safari and many native views, not in Chrome or Electron apps.
- An agent cannot use a background tab of your browser window; it opens a window of its own.
- When an agent works in the app you are typing in, it waits for your pauses.
- Code editors such as VS Code do not expose their text through accessibility; agents read them from the screenshot.
- LibreOffice ignores posted clicks (menus and keyboard work).
- The Windows beta has its own list of limits in [docs/windows.md](docs/windows.md).

## Privacy and permissions

TandemClick runs locally. An agent sees only the windows it works in, and only the agent you connected sees them. On the Mac it needs Accessibility and Screen Recording, which you grant in System Settings. The app talks to tandemclick.com for the trial, the subscription and updates, and, only when you turn on web connections, to relay calls from Claude or ChatGPT in the browser. The app has no analytics, tracking or crash reporting. The website sets no cookies and loads nothing from third parties; it only counts page visits and downloads per day and source, with nothing stored about the visitor. Details: [docs/privacy.md](docs/privacy.md) and the [privacy policy](https://tandemclick.com/privacy/).

An agent with TandemClick can do what you can do in your apps. Content on screen can try to steer it (prompt injection), so give it tasks you would hand to an assistant and watch what it does in sensitive apps.

## Support

- Bugs and feature requests: [open an issue](https://github.com/tandemclick/tandemclick/issues/new/choose).
- Everything else, including billing: hello@tandemclick.com
- Security reports: see [SECURITY.md](SECURITY.md).

## License

The TandemClick app is proprietary software under its [terms](https://tandemclick.com/terms/). The files in this repository may be used and shared to install, configure, document or list TandemClick; see [LICENSE](LICENSE).
