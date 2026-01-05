import requests
import json
import re
import uuid as uuid_lib

API_URL = "https://postserv.post.gov.tw/pstmail/EsoafDispatcher"
QUERY_PAGE = "https://postserv.post.gov.tw/pstmail/main_mail.html"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Origin": "https://postserv.post.gov.tw",
    "Referer": "https://postserv.post.gov.tw/pstmail/main_mail.html",
    "Content-Type": "application/json;charset=UTF-8",
    "Accept": "application/json, text/plain, */*",
}


def fetch_status(tracking_no: str, debug=False, captcha=None):
    """查詢中華郵政郵件狀態（用 query2 模式，不需要驗證碼）"""
    # query2 模式簡化 payload，不需要 uuid 和 captcha
    payload = {
        "header": {
            "InputVOClass": "com.systex.jbranch.app.server.post.vo.EB500100InputVO",
            "TxnCode": "EB500100",
            "BizCode": "query2",  # 用 query2 而不是 query
            "StampTime": True,
            "SupvPwd": "",
            "TXN_DATA": {},
            "SupvID": "",
            "CustID": "",
            "REQUEST_ID": "",
            "ClientTransaction": True,
            "DevMode": False,
            "SectionID": "esoaf"
        },
        "body": {
            "MAILNO": tracking_no,  # 簡化為單一 MAILNO
            "pageCount": 10
        }
    }

    try:
        resp = requests.post(API_URL, json=payload, headers=HEADERS, timeout=10)
        resp.raise_for_status()
        return _parse_api_response(resp.json(), tracking_no, debug=debug)
    except Exception as e:
        print(f"Error: {e}")
        return []


def _parse_api_response(data, tracking_no: str, debug=False):
    try:
        if not isinstance(data, list) or len(data) == 0:
            return []

        result = data[0]
        body = result.get("body", {})

        if body.get("messageType") == "Error":
            if debug:
                print(f'API Error: {body.get("msgData")}')
            return []

        # query2 模式用 host_rs 而不是 host_rst
        host_rs = body.get("host_rs")
        if not host_rs:
            if debug:
                print("No data found")
            return []

        items = host_rs.get("ITEM", []) if isinstance(host_rs, dict) else []
        events = []

        for item in items:
            datime = item.get("DATIME", "")
            if len(datime) >= 14:
                formatted_time = f"{datime[:4]}/{datime[4:6]}/{datime[6:8]} {datime[8:10]}:{datime[10:12]}:{datime[12:14]}"
            else:
                formatted_time = datime

            # BRHNC 而不是 BRNK
            event = {
                "time": formatted_time,
                "place": item.get("BRHNC") or item.get("BRNK", ""),
                "status": item.get("STATUS", "")
            }
            events.append(event)
            if debug:
                print(f"  - {event['time']} | {event['place']} | {event['status']}")

        return events
    except Exception as e:
        if debug:
            print(f"Parse Error: {e}")
        return []

