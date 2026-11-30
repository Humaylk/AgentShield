# AS-05: Development authentication

Set AGENTSHIELD_AGENTS in the server process environment to a JSON object keyed by agent ID. Each entry contains a unique random token (at least 32 characters) and a role (research or operator). The API reads Authorization: Bearer <token>. Identity and role are derived server-side. Invalid/missing credentials return 401; malformed configuration returns 503. Even valid credentials receive 403 until authorization is implemented.

PowerShell example (generates a random token locally):

```powershell
$token = .\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(32))"
$env:AGENTSHIELD_AGENTS = @{ 'research-demo' = @{ token = $token; role = 'research' } } | ConvertTo-Json -Depth 4 -Compress
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Never commit or share real tokens. This is local development authentication, not a production identity service. Production requires TLS, secret management, credential rotation, rate limits and stronger identity controls. No tool executes yet.
