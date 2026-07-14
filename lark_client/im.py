import json


class IMAPI:
    """Instant messaging (IM) operations."""

    _RECEIVE_ID_TYPES = {"open_id", "user_id", "union_id", "email", "chat_id"}

    def __init__(self, client):
        self._client = client

    def send_text(self, receive_id: str, text: str, receive_id_type: str = "open_id") -> dict:
        if receive_id_type not in self._RECEIVE_ID_TYPES:
            raise ValueError(f"receive_id_type must be one of {self._RECEIVE_ID_TYPES}")
        data = self._client.request(
            "POST",
            "/im/v1/messages",
            params={"receive_id_type": receive_id_type},
            json={
                "receive_id": receive_id,
                "msg_type": "text",
                "content": json.dumps({"text": text}),
            },
        )
        return data["data"]

    def send_card(self, receive_id: str, card: dict, receive_id_type: str = "open_id") -> dict:
        if receive_id_type not in self._RECEIVE_ID_TYPES:
            raise ValueError(f"receive_id_type must be one of {self._RECEIVE_ID_TYPES}")
        data = self._client.request(
            "POST",
            "/im/v1/messages",
            params={"receive_id_type": receive_id_type},
            json={
                "receive_id": receive_id,
                "msg_type": "interactive",
                "content": json.dumps(card),
            },
        )
        return data["data"]
