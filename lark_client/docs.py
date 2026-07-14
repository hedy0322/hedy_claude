class DocxAPI:
    """New-version Feishu Docs (Docx) operations."""

    def __init__(self, client):
        self._client = client

    def get_raw_content(self, document_id: str) -> str:
        data = self._client.request(
            "GET", f"/docx/v1/documents/{document_id}/raw_content"
        )
        return data["data"]["content"]

    def create_document(self, title: str, folder_token: str = None) -> dict:
        body = {"title": title}
        if folder_token:
            body["folder_token"] = folder_token
        data = self._client.request("POST", "/docx/v1/documents", json=body)
        return data["data"]["document"]

    def list_blocks(self, document_id: str, page_size: int = 500) -> list:
        blocks = []
        page_token = None
        while True:
            params = {"page_size": page_size}
            if page_token:
                params["page_token"] = page_token
            data = self._client.request(
                "GET", f"/docx/v1/documents/{document_id}/blocks", params=params
            )
            blocks.extend(data["data"]["items"])
            if not data["data"].get("has_more"):
                break
            page_token = data["data"]["page_token"]
        return blocks

    def append_text_block(self, document_id: str, block_id: str, text: str, index: int = 0) -> dict:
        """Append a plain text paragraph block as a child of block_id (use the
        document_id itself as block_id to append at the document root)."""
        data = self._client.request(
            "POST",
            f"/docx/v1/documents/{document_id}/blocks/{block_id}/children",
            json={
                "index": index,
                "children": [
                    {
                        "block_type": 2,
                        "text": {"elements": [{"text_run": {"content": text}}]},
                    }
                ],
            },
        )
        return data["data"]
