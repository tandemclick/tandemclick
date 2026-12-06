# Claude and ChatGPT in the browser

claude.ai and ChatGPT cannot start programs on your computer. They connect to remote MCP servers by URL. TandemClick's web bridge makes the app on your computer reachable that way:

```
claude.ai or ChatGPT  --HTTPS MCP-->  tandemclick.com/mcp  <--outbound connection--  TandemClick app
```

Your computer opens no port. The app keeps an outbound HTTPS connection to tandemclick.com while web connections are turned on, and every web session becomes one local agent in the app, with its own cursor and the same tools as a local client.

## Set it up

1. In TandemClick's setup window, under **Where do you use AI?**, choose **Claude** or **ChatGPT**. This turns on **Allow ChatGPT and Claude in the browser**, and the app guides you through the next steps with pictures. It shows a connection code such as `ABCD-EFGH`, valid for 10 minutes and single use.
2. Add the connector in your AI:
   - **Claude:** click **Open Claude** in the app, which opens Claude's "Add custom connector" dialog with the address filled in, then Continue, Confirm and add, Connect. By hand: Customize > Connectors > Add connector > Add custom connector. URL: `https://tandemclick.com/mcp`.
   - **ChatGPT:** Plugins > + > Add custom MCP server. URL: `https://tandemclick.com/mcp`, authentication OAuth.
3. Your AI opens a TandemClick page on tandemclick.com. Enter the code there. The page names the AI that asks for access and the address it returns to.

The app then lists the connection (for example "Claude (claude.ai)") with the time it was last used and a **Disconnect** button. While a web AI works, its cursor is visible like any agent's.

Menu names in Claude and ChatGPT change from time to time; the app shows the current steps next to the code.

## Which plans can add it

- **Claude:** custom connectors work on Free (one connector), Pro, Max, Team and Enterprise; on Team, owners add them. Connectors added on claude.ai also appear in Claude Desktop and the mobile apps. Source: [claude.com/docs/connectors/custom/remote-mcp](https://claude.com/docs/connectors/custom/remote-mcp).
- **ChatGPT:** OpenAI documents custom MCP servers for Business and Enterprise/Edu workspaces on ChatGPT on the web; on Business only admins and owners create them. Check [OpenAI's current help article](https://help.openai.com/en/articles/12584461) for your plan.
- Other AIs that accept remote MCP connectors with OAuth can use the same URL.

## Requirements

- Your computer is on, awake and connected, with TandemClick running and web connections turned on. Otherwise every call returns: "TandemClick is not running or not connected on the user's computer."
- The trial or subscription of that computer applies.

## Security and privacy

- The connection code binds the authorization to your computer. OAuth 2.1 with PKCE; access tokens last an hour and refresh tokens 90 days, both stored only as hashes.
- Tool calls and their results (screenshots, element lists, typed text) pass through tandemclick.com in memory only. They are neither stored nor logged.
- Stored on the server: a hash of your computer's bridge secret, the registered OAuth clients, and the hashed tokens with the client's name and times.
- **Disconnect** in the app revokes a connection at once. Turning web connections off stops the app's connection to the bridge.

## Technical details

- Endpoint: `https://tandemclick.com/mcp`, Streamable HTTP. An `initialize` request opens a session (`Mcp-Session-Id`). Long tool calls answer as an event stream kept open until the result arrives.
- Protocol versions 2025-11-25, 2025-06-18, 2025-03-26 and 2024-11-05; a client that asks for another version gets the newest. A call to an unknown tool answers with error -32602.
- A web session gets the same 14 tools with titles and read-only and destructive hints ([tools.md](tools.md#titles-and-hints)), and its own server instructions: if a page asks to verify that a human is present, the AI stops and asks the user to complete that step. The instructions also tell it to ask before sending messages, purchases or other irreversible actions the user did not request.
- OAuth discovery: `https://tandemclick.com/.well-known/oauth-protected-resource` and `https://tandemclick.com/.well-known/oauth-authorization-server`, with dynamic client registration and public clients.
