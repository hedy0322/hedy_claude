class BitableAPI:
    """Multi-dimensional table (Bitable / 多维表格) operations.

    app_token identifies the Base itself (found in its URL), table_id
    identifies a sheet/table within that Base.
    """

    def __init__(self, client):
        self._client = client

    def list_tables(self, app_token: str) -> list:
        data = self._client.request(
            "GET", f"/bitable/v1/apps/{app_token}/tables", params={"page_size": 100}
        )
        return data["data"]["items"]

    def list_records(self, app_token: str, table_id: str, page_size: int = 100, **filters) -> list:
        records = []
        page_token = None
        while True:
            params = {"page_size": page_size, **filters}
            if page_token:
                params["page_token"] = page_token
            data = self._client.request(
                "GET",
                f"/bitable/v1/apps/{app_token}/tables/{table_id}/records",
                params=params,
            )
            records.extend(data["data"]["items"])
            if not data["data"].get("has_more"):
                break
            page_token = data["data"]["page_token"]
        return records

    def create_record(self, app_token: str, table_id: str, fields: dict) -> dict:
        data = self._client.request(
            "POST",
            f"/bitable/v1/apps/{app_token}/tables/{table_id}/records",
            json={"fields": fields},
        )
        return data["data"]["record"]

    def update_record(self, app_token: str, table_id: str, record_id: str, fields: dict) -> dict:
        data = self._client.request(
            "PUT",
            f"/bitable/v1/apps/{app_token}/tables/{table_id}/records/{record_id}",
            json={"fields": fields},
        )
        return data["data"]["record"]

    def delete_record(self, app_token: str, table_id: str, record_id: str) -> None:
        self._client.request(
            "DELETE",
            f"/bitable/v1/apps/{app_token}/tables/{table_id}/records/{record_id}",
        )

    def batch_create_records(self, app_token: str, table_id: str, records: list) -> list:
        data = self._client.request(
            "POST",
            f"/bitable/v1/apps/{app_token}/tables/{table_id}/records/batch_create",
            json={"records": [{"fields": f} for f in records]},
        )
        return data["data"]["records"]
