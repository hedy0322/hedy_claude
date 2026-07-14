"""List records from a Base table.

Usage:
    export LARK_APP_ID=...
    export LARK_APP_SECRET=...
    python examples/bitable_example.py <app_token> <table_id>

app_token/table_id are found in the Base's URL:
https://xxx.feishu.cn/base/<app_token>?table=<table_id>
"""
import sys

from lark_client import LarkClient

if __name__ == "__main__":
    app_token, table_id = sys.argv[1], sys.argv[2]
    client = LarkClient()
    records = client.bitable.list_records(app_token, table_id)
    print(f"{len(records)} records:")
    for r in records:
        print(r["record_id"], r["fields"])
