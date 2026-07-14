import os

import requests

from .auth import TokenManager
from .bitable import BitableAPI
from .docs import DocxAPI
from .im import IMAPI

DEFAULT_BASE_URL = "https://open.feishu.cn/open-apis"


class LarkAPIError(Exception):
    def __init__(self, code, msg, response=None):
        super().__init__(f"lark api error {code}: {msg}")
        self.code = code
        self.msg = msg
        self.response = response


class LarkClient:
    """Thin wrapper around the Feishu/Lark Open Platform REST API.

    Credentials are read from arguments or the LARK_APP_ID / LARK_APP_SECRET
    environment variables -- never hardcode them in source or commit them.
    """

    def __init__(self, app_id: str = None, app_secret: str = None, base_url: str = None):
        app_id = app_id or os.environ.get("LARK_APP_ID")
        app_secret = app_secret or os.environ.get("LARK_APP_SECRET")
        if not app_id or not app_secret:
            raise ValueError(
                "app_id/app_secret required (pass explicitly or set "
                "LARK_APP_ID / LARK_APP_SECRET env vars)"
            )

        self.base_url = base_url or os.environ.get("LARK_BASE_URL", DEFAULT_BASE_URL)
        self._session = requests.Session()
        self._tokens = TokenManager(app_id, app_secret, self.base_url, self._session)

        self.bitable = BitableAPI(self)
        self.docs = DocxAPI(self)
        self.im = IMAPI(self)

    def request(self, method: str, path: str, **kwargs) -> dict:
        headers = kwargs.pop("headers", {})
        headers["Authorization"] = f"Bearer {self._tokens.get_token()}"
        resp = self._session.request(
            method, f"{self.base_url}{path}", headers=headers, timeout=30, **kwargs
        )
        resp.raise_for_status()
        data = resp.json()
        if data.get("code") != 0:
            raise LarkAPIError(data.get("code"), data.get("msg"), data)
        return data
