import time
import threading

import requests


class LarkAuthError(Exception):
    pass


class TokenManager:
    """Fetches and caches a tenant_access_token, refreshing shortly before expiry."""

    def __init__(self, app_id: str, app_secret: str, base_url: str, session: requests.Session):
        self._app_id = app_id
        self._app_secret = app_secret
        self._base_url = base_url
        self._session = session
        self._lock = threading.Lock()
        self._token = None
        self._expires_at = 0.0

    def get_token(self) -> str:
        with self._lock:
            if self._token is None or time.time() >= self._expires_at:
                self._refresh()
            return self._token

    def _refresh(self) -> None:
        resp = self._session.post(
            f"{self._base_url}/auth/v3/tenant_access_token/internal",
            json={"app_id": self._app_id, "app_secret": self._app_secret},
            timeout=10,
        )
        resp.raise_for_status()
        data = resp.json()
        if data.get("code") != 0:
            raise LarkAuthError(f"failed to obtain tenant_access_token: {data}")
        self._token = data["tenant_access_token"]
        # Refresh 5 minutes early to avoid using a token that expires mid-request.
        self._expires_at = time.time() + data["expire"] - 300
