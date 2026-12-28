# How TandemClick compares

There are several ways to let an AI agent use the apps on your computer. This page compares TandemClick with the built-in computer use of Claude and Codex and with open-source drivers, based on each vendor's own documentation with links to the original sources. Products change quickly; check the linked sources before you decide.

## Claude computer use

- **Claude Desktop and Cowork** (macOS and Windows): it has a background mode in which it works while you keep working and generally waits while you type. Anthropic's Desktop docs name macOS 15 or later and Windows for it. We have not tested it on Windows. Outside background mode it hides your other windows. Available on Pro, Max and Ultra, and since November 2026 in beta for Team and Enterprise. Source: [code.claude.com/docs/en/desktop](https://code.claude.com/docs/en/desktop), [support.claude.com/en/articles/14128542](https://support.claude.com/en/articles/14128542).
- **Claude Code CLI** (macOS only): a built-in `computer-use` MCP server. On macOS 15 or later with Claude Code 2.1.340 or later it works in the background. On older versions it hides other visible apps while Claude works. Only one session at a time can use the computer. Pro, Max or Ultra plan; not with an API key, Bedrock, Vertex or Foundry, and not in `claude -p`. Source: [code.claude.com/docs/en/computer-use](https://code.claude.com/docs/en/computer-use).
- Claude Code applies control tiers per app category: view only for browsers and trading platforms, click only for terminals and IDEs, full control otherwise.

## Codex computer use

- In the Codex and ChatGPT desktop apps on macOS, computer use can run a task in the background. On Windows it runs on the active desktop, takes over foreground input and needs the target app visible. It cannot automate terminal apps, and availability is limited by region. Source: [learn.chatgpt.com/docs/computer-use](https://learn.chatgpt.com/docs/computer-use).

## ChatGPT Skydive

- A voice and text assistant in the ChatGPT desktop app, launched on 14 December 2026. It sends a live video of the desktop to OpenAI's model, clicks and types in your apps on your screen, and answers with text, drawings and annotations on an overlay. Your mouse and typing take priority and can pause it. It needs macOS 26 or later, or Windows 10 version 2004 or later including Windows 11 (rolling out since 18 December 2026). Plans: ChatGPT Pro 100, Pro 200 and Pro 500, except in the EEA, the UK and Switzerland, and a Business Premium seat everywhere ChatGPT is available. Until 2 January 2027 eligible Plus accounts outside those regions and Business Standard seats can try up to one hour a week. Usage shares the ChatGPT and Codex allowance, and listening counts even when you are silent. Sources: [openai.com/index/meet-skydive](https://openai.com/index/meet-skydive/), [help.openai.com/en/articles/20001745](https://help.openai.com/en/articles/20001745), [learn.chatgpt.com/docs/features/skydive](https://learn.chatgpt.com/docs/features/skydive), checked on 26 December 2026.

### Open-source Skydive alternatives

| | Runs on | Voice | Good to know |
| --- | --- | --- | --- |
| [Freefall](https://github.com/walidboulanouar/freefall) (MIT) | macOS 14 or later on Apple silicon, previews for Windows and Linux | Yes | Any model, local ones included. Has a background mode. One agent acts at a time. |
| [Opensky](https://github.com/saadkamal/opensky) (MIT) | macOS, Windows, Linux | Yes | ChatGPT sign-in, API keys or a local model. Typing can pause it, moving the mouse does not. |
| TandemClick (paid, 7-day trial) | macOS 15 or later, Windows 10 and 11 in beta | No | Several agents in separate windows with the AI you already use. |

**OpenSkydive is not one project.** On 28 December 2026 GitHub listed 78 repositories with "openskydive" in the name that were created since Skydive's launch. We found none in OpenAI's account. We downloaded five that offer a finished app and checked who signed the files. We did not run them. The descriptions come from each README.

| Project | What it is for | Mac download | Windows download |
| --- | --- | --- | --- |
| [Anil-matcha/open-skydive](https://github.com/Anil-matcha/open-skydive) 0.1.4 | Voice and text, also with a Claude or ChatGPT plan through Claude Code or Codex | Signed and notarized | Not signed |
| [Valen-Team/open-skydive](https://github.com/Valen-Team/open-skydive) 0.6.6 | Voice and text, offline speech recognition for English and Mandarin | Signed and notarized | Not signed |
| [ThinkFlowLab/openSkydive](https://github.com/ThinkFlowLab/openSkydive) 0.3.4 | Voice, text and MCP, hosted or local models | Not from a registered Apple developer, macOS rejects it at first | Not signed |
| [Mars-CRM-Agent/OpenSkydive](https://github.com/Mars-CRM-Agent/OpenSkydive) 0.1.66 | Several agents over MCP in background windows, the closest to TandemClick | Signed and notarized | Not signed |
| [cyanseek/OpenSkydive-Windows](https://github.com/cyanseek/OpenSkydive-Windows) 0.12.0 | Voice, text and MCP on Windows | None | Not signed |

In the same check both downloads of Opensky 0.9.19 were signed and those of Freefall 0.3.2 were not. A signature shows who published an app, not that it is safe. [How to check your own copy](https://tandemclick.com/guides/skydive-alternative/#openskydive).

[We ran five tasks with Freefall and TandemClick](https://tandemclick.com/guides/freefall-vs-tandemclick/#test). [Compare the options and check Skydive eligibility](https://tandemclick.com/guides/skydive-alternative/).

## Open-source drivers

[Our background input test](../background-test/) includes the raw observations and a script to recompute the results.

- **Cua Driver** (MIT, cross-platform): background cursors per session, but sessions share keyboard and focus; `clipboard_write` replaces the system clipboard; it can use inactive Chrome tabs. Source: [cua.ai/docs](https://cua.ai/docs).
- **Peekaboo** (MIT, macOS 15): a scriptable CLI and MCP server; some actions need foreground consent, and there is no cursor overlay for targeted background input. Source: [github.com/openclaw/Peekaboo](https://github.com/openclaw/Peekaboo).
- **Windows-MCP** (MIT, Windows): UI Automation based; desktop actions take ownership of the desktop and use the real Windows clipboard. Source: [github.com/CursorTouch/Windows-MCP](https://github.com/CursorTouch/Windows-MCP).
- Many other open-source MCP servers drive the real pointer and keyboard, so you cannot work while they run.

## Where TandemClick differs

- **Any MCP client:** Claude Code, Codex CLI, Cursor, VS Code, opencode, Gemini CLI and others, also on Claude Team or Enterprise plans and with API keys, plus claude.ai and ChatGPT in the browser through the web bridge.
- **Several agents at once,** each with its own cursor, keyboard, clipboard and windows.
- **Its own clipboard per agent,** separate from yours and from every other agent's.
- **Windows** (beta) with background windows, in addition to the Mac.
- **Human motion:** curved pointer paths and typing with a human rhythm.

## Where the others are the better choice

- Built-in computer use costs nothing extra if your plan and client include it, and needs no other app.
- Skydive takes spoken requests, answers on your screen and is fast; TandemClick has no voice control and shows no answers on screen.
- Cua Driver and Peekaboo are free, open source and scriptable. Cua Driver runs on more platforms and can use inactive Chrome tabs.
- For web pages only, a browser automation tool such as Playwright MCP is faster and more precise than any computer use.

TandemClick's own limits are in the [README](../README.md#limits) and, for Windows, in [windows.md](windows.md).

Longer comparisons: [Claude vs Codex computer use vs TandemClick](https://tandemclick.com/guides/claude-vs-codex-computer-use/), [Skydive alternative](https://tandemclick.com/guides/skydive-alternative/), [Cua Driver vs TandemClick](https://tandemclick.com/guides/cua-driver-vs-tandemclick/), [Peekaboo vs TandemClick](https://tandemclick.com/guides/peekaboo-vs-tandemclick/).
