# Architecture

The agent is untrusted. Future gateway stages: authenticate credentials, derive roles server-side, validate request and tool arguments, evaluate deterministic policies (default deny), dispatch only registered tools, redact and persist audit events. Tools must not be directly reachable by the agent. PostgreSQL and React will provide protected monitoring. Granite and MCP are optional integrations. Current prototype denies all requests; no production security guarantees.
