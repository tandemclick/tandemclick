# Troubleshooting

**The agent has no TandemClick tools.** Start a new session of the agent; MCP servers load when a session starts. If they are still missing, open TandemClick and click **Connect again**, or use **Set up manually** and compare the entry with your client's configuration ([connect.md](connect.md)).

**"TandemClick trial ended. Open TandemClick to choose a plan."** The 7-day trial is over. Open the app to choose a plan, or enter your license key.

**"TandemClick needs an internet connection once to start the free 7-day trial."** Connect the computer to the internet and try again.

**"TandemClick is not running or not connected on the user's computer."** (claude.ai, ChatGPT) Open TandemClick on that computer and check that **Allow ChatGPT and Claude in the browser** is turned on (setup window, **Claude or ChatGPT in the browser** > Manage). The computer must be awake and online.

**The connection code is not accepted.** Codes work once and for 10 minutes. Get a new one in the app.

**The agent cannot see a window.** Minimized and hidden windows cannot be seen or operated. Unminimize the window, or let the agent open its own with `launch_app`. On the Mac, check that Screen Recording is allowed in System Settings > Privacy & Security.

**Clicks and typing do nothing on the Mac.** Check Accessibility in System Settings > Privacy & Security.

**Hover menus do not open.** Hover without a pressed button works in Safari and many native apps, not in Chrome or Electron apps.

**A drag of a file or tab was cancelled.** System drag and drop follows the real mouse, so TandemClick cancels it instead of dropping in the wrong place. Use the app's menu commands, or the shell, to move files.

**Still stuck?** [Open an issue](https://github.com/tandemclick/tandemclick/issues/new/choose) with your TandemClick version, your OS version, the client and the tool call that failed, or write to hello@tandemclick.com.
