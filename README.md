# lark_client

A small Python wrapper around the Feishu/Lark Open Platform REST API, covering
the three areas most commonly needed for HR/ops tooling:

- **Bitable** (多维表格 Base): list tables, list/create/update/delete records
- **Docx** (文档): read raw content, create documents, append blocks
- **IM** (消息): send text/card messages to a user or group chat

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # fill in LARK_APP_ID / LARK_APP_SECRET, then `source .env`
```

Credentials are read from the `LARK_APP_ID` / `LARK_APP_SECRET` environment
variables (or passed explicitly to `LarkClient(app_id=..., app_secret=...)`).
**Never commit real credentials** — `.env` is gitignored.

If you're on the international Lark instance rather than Feishu, set
`LARK_BASE_URL=https://open.larksuite.com/open-apis`.

## Required app permissions

This is a self-built ("自建应用") Feishu app. Having an App ID/Secret only
authenticates the app — you must also grant it API scopes in the
[developer console](https://open.feishu.cn/app) under "权限管理", and the app
must be published/enabled for your tenant. Scopes needed per feature:

| Feature | Scopes |
| --- | --- |
| Bitable read | `bitable:app:readonly` |
| Bitable read/write | `bitable:app` |
| Docx read | `docx:document:readonly` |
| Docx read/write | `docx:document` |
| Send messages | `im:message`, `im:message:send_as_bot` |

## Usage

```python
from lark_client import LarkClient

client = LarkClient()
records = client.bitable.list_records(app_token="...", table_id="...")
content = client.docs.get_raw_content(document_id="...")
client.im.send_text(receive_id="...", text="hello", receive_id_type="email")
```

See `examples/` for runnable scripts.

## Network note

Feishu's API (`open.feishu.cn`) must be reachable outbound from wherever you
run this. If you're running it inside a Claude Code on the web / remote
sandbox, check that environment's outbound network policy allows
`open.feishu.cn` (and `open.larksuite.com` for the international instance) —
otherwise run it from a machine with unrestricted network access.
