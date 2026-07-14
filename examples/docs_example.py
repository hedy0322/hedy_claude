"""Read a Docx document's plain-text content.

Usage:
    export LARK_APP_ID=...
    export LARK_APP_SECRET=...
    python examples/docs_example.py <document_id>

document_id is found in the doc's URL: https://xxx.feishu.cn/docx/<document_id>
"""
import sys

from lark_client import LarkClient

if __name__ == "__main__":
    document_id = sys.argv[1]
    client = LarkClient()
    print(client.docs.get_raw_content(document_id))
