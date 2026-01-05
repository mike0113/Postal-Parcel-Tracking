import os
import re
from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage, FlexSendMessage

from crawler import fetch_status
from flex_builder import build_flex_message

TRACKING_PATTERN = re.compile(r"^\d{14,20}$")

app = Flask(__name__)

LINE_CHANNEL_SECRET = os.environ.get("CHANNEL_SECRET")
LINE_CHANNEL_ACCESS_TOKEN = os.environ.get("CHANNEL_ACCESS_TOKEN")

if not LINE_CHANNEL_SECRET or not LINE_CHANNEL_ACCESS_TOKEN:
    raise RuntimeError("Missing LINE channel secrets; set LINE_CHANNEL_SECRET and LINE_CHANNEL_ACCESS_TOKEN")

line_bot_api = LineBotApi(LINE_CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(LINE_CHANNEL_SECRET)


@app.route("/callback", methods=["POST"])
def callback():
    signature = request.headers.get("X-Line-Signature", "")
    body = request.get_data(as_text=True)
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)
    return "OK"


@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    text = (event.message.text or "").strip()
    if not TRACKING_PATTERN.match(text):
        line_bot_api.reply_message(
            event.reply_token,
            TextSendMessage(text="請輸入14或20位數字的郵件查詢號碼"),
        )
        return

    try:
        events = fetch_status(text)
        flex_payload = build_flex_message(text, events)
        line_bot_api.reply_message(
            event.reply_token,
            FlexSendMessage(
                alt_text=flex_payload["altText"], contents=flex_payload["contents"]
            ),
        )
    except Exception:
        line_bot_api.reply_message(
            event.reply_token, TextSendMessage(text="查詢失敗或查無資料，請稍後再試")
        )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
