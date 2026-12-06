# TandemClick plugin

This plugin teaches Claude how to operate desktop apps on your Mac or Windows PC with [TandemClick](https://tandemclick.com/): its own cursor, keyboard and clipboard, in background windows, while you keep working. It contains one skill, `operate-apps`, with the workflow for TandemClick's tools, and a reference to TandemClick's remote MCP connector at `https://tandemclick.com/mcp`.

## Install

In Claude Code:

```
/plugin install tandemclick --marketplace tandemclick/tandemclick
```

On claude.ai and in Cowork, add it from the plugin directory once it is listed there.

## What you need

- The TandemClick app on your computer: macOS 15 or later, or Windows 10 or 11 (beta). Download it from [tandemclick.com/download](https://tandemclick.com/download/). It is a paid app with a 7-day free trial, no card needed; then $12.99 per month or $69.99 per year.
- For claude.ai and Cowork: in the app's setup, under **Where do you use AI?**, choose **Claude**. The app turns on **Allow ChatGPT and Claude in the browser** and shows a connection code. When you connect the plugin's connector, Claude opens a page on tandemclick.com where you enter that code.
- For Claude Code: under **Where do you use AI?**, choose **An app on this Mac** (or **PC**) and click **Connect automatically**; this adds a local connection, which is faster. The skill works with either connection.

## What the plugin runs and sends

- The skill is instructions only; it runs no code.
- The connector sends Claude's tool calls to `https://tandemclick.com/mcp`, which relays them to the TandemClick app on your computer and returns the results (screenshots of the window the agent works in, its accessibility elements, and what was typed). They pass through in memory and are not stored or logged. Stored on the server are a hash of the computer's bridge secret, the registered OAuth clients and hashed tokens with the client name and times.
- Nothing else is fetched or sent.

## Examples

- "Use TandemClick to open the calendar and add a meeting tomorrow at 10."
- "Add the invoices from this email to my spreadsheet in Numbers."
- "Fill in the contact form on example.com in a Safari window of your own, then show me before you submit."

## Privacy policy

TandemClick's privacy policy is at [tandemclick.com/privacy](https://tandemclick.com/privacy/). It covers what the app and the web bridge collect (a hashed device id, platform and app version for the trial and license; the bridge data above), how it is used and stored, third parties (Stripe for payments), retention, and contact.

## Support

[Issues](https://github.com/tandemclick/tandemclick/issues) or hello@tandemclick.com.
