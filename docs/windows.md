# TandemClick for Windows (beta)

Windows 10 (version 1903 or later) and Windows 11, x64 and ARM64. Same tools as on the Mac, same trial and prices.

## Install

1. Download the ZIP for your PC from [tandemclick.com/download](https://tandemclick.com/download/).
2. Right-click it, choose "Extract All", and open `TandemClick.exe` in the extracted folder. If your browser warns about the download, choose "Keep". The beta is not code-signed yet, so Windows SmartScreen asks once: "More info", then "Run anyway".
3. Choose **Install for me**. No administrator rights are needed.
4. Under **Where do you use AI?**, choose **An app on this PC** and click **Connect automatically** to add TandemClick to Claude Code, Claude Desktop, Codex, Cursor and VS Code where installed, or **Set up by hand** for the entry to copy.

The setup reopens from Start menu > TandemClick. Claude and ChatGPT in the browser (the web bridge) are set up from the same question, **Where do you use AI?**

## How it works

Agents read windows through UI Automation (Java apps through the Java Access Bridge) plus a screenshot of that window, also when it is covered. Native apps run at full speed. On web pages, input is paced by default. From version 1.1.33, turn on **Faster** in the TandemClick tray menu to speed up web input too. Agents can request `pace: "fast"` for a single action. Use `screenshot: false` when the list of controls is enough to skip image capture. Every agent gets its own drawn cursor with a name tag, its own input target and its own private text clipboard; copy and paste do not use the Windows clipboard. Hidden app windows are used in place, invisibly; no virtual machine, driver or extra monitor is needed. `launch_app` starts apps, files and URLs behind your windows; browsers open a URL in a new window, not as a tab in yours.

Input to the window you are working in is refused. An agent can use another window of the same app; its actions there, other than typing, wait for a pause in your typing.

## Limits of the beta

- Full background isolation and parity with the Mac are not reached yet. Isolation was measured for tested app types (Notepad, WinForms, WPF, Edge, Explorer, RichEdit), not for every app.
- Minimized windows are not restored in the background.
- Chrome and Edge pages in hidden windows can freeze or show blank.
- Typing into Edge's address bar does not land; agents open URLs with `launch_app`.
- WPF apps: pointer gestures such as drags fail with an explanation; `set_value` works only for standard text boxes.
- System drag and drop is unsupported (Explorer file copy and move have their own adapter).
- Formatted copy and paste only between RichEdit controls; HTML and file clipboard formats are unavailable; app-specific clipboard writes are not virtualized.
- Apps that need administrator rights are refused, and low-integrity or AppContainer (sandboxed) processes are not supported input targets.
- It needs a signed-in desktop session and does not bypass the Windows sign-in.
