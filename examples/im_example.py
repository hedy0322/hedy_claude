"""Send a text message to a user or group chat.

Usage:
    export LARK_APP_ID=...
    export LARK_APP_SECRET=...
    python examples/im_example.py <receive_id> <text> [receive_id_type]

receive_id_type defaults to "open_id"; use "email" or "chat_id" as needed.
"""
import sys

from lark_client import LarkClient

if __name__ == "__main__":
    receive_id = sys.argv[1]
    text = sys.argv[2]
    receive_id_type = sys.argv[3] if len(sys.argv) > 3 else "open_id"
    client = LarkClient()
    result = client.im.send_text(receive_id, text, receive_id_type=receive_id_type)
    print(result)
