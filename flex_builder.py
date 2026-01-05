def build_flex_message(tracking_no: str, events: list[dict], max_events=10):
    """
    構建精美的 LINE Flex Message 卡片 - 郵件追蹤
    
    Args:
        tracking_no: 郵件號碼
        events: 物流事件列表
        max_events: 最多顯示的事件數（預設 10，超過會截斷以符合 30KB 限制）
    """
    # 限制顯示的事件數量，防止超過 LINE 的 30KB Flex Message 限制
    display_events = events[:max_events]
    total_events = len(events)
    
    # 構建時間軸事件
    rows = []
    for idx, ev in enumerate(display_events):
        time_str = ev.get("time", "")
        place_str = ev.get("place", "").strip()
        status_str = ev.get("status", "").strip()
        
        # 解析日期時間為更易讀的格式
        if len(time_str) >= 16:  # "2025/10/31 15:19"
            date_part = time_str[:10]
            time_part = time_str[11:16]
        else:
            date_part = time_str[:10] if len(time_str) >= 10 else time_str
            time_part = time_str[11:] if len(time_str) > 11 else ""
        
        # 為第一條（最新）加上特殊樣式
        is_latest = idx == 0
        status_color = "#00B853" if is_latest else "#555555"  # 最新為綠色
        
        # 構建狀態文字元素
        status_element = {
            "type": "text",
            "text": f"✓ {status_str}",
            "size": "sm",
            "color": status_color,
        }
        if is_latest:
            status_element["weight"] = "bold"
        
        rows.append({
            "type": "box",
            "layout": "vertical",
            "margin": "md" if idx > 0 else "sm",
            "spacing": "sm",
            "contents": [
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {
                            "type": "text",
                            "text": "📅",
                            "size": "xs",
                            "flex": 0,
                        },
                        {
                            "type": "text",
                            "text": date_part,
                            "size": "xs",
                            "color": "#999999",
                            "flex": 2,
                        },
                        {
                            "type": "text",
                            "text": time_part,
                            "size": "xs",
                            "color": "#FF6B00",
                            "weight": "bold",
                            "flex": 1,
                        }
                    ]
                },
                {
                    "type": "box",
                    "layout": "horizontal",
                    "contents": [
                        {
                            "type": "text",
                            "text": "📍",
                            "size": "xs",
                            "flex": 0,
                        },
                        {
                            "type": "text",
                            "text": place_str,
                            "size": "sm",
                            "weight": "bold",
                            "color": "#333333",
                            "flex": 5,
                            "wrap": True,
                        }
                    ]
                },
                status_element
            ]
        })
    
    if not rows:
        rows.append({
            "type": "box",
            "layout": "vertical",
            "margin": "md",
            "contents": [
                {
                    "type": "text",
                    "text": "❌ 查無資料或格式錯誤",
                    "size": "sm",
                    "color": "#ff5555",
                    "align": "center"
                }
            ]
        })
    
    # 構建卡片內容
    body_contents = [
        {
            "type": "box",
            "layout": "vertical",
            "spacing": "sm",
            "contents": [
                {
                    "type": "text",
                    "text": "📬 中華郵政物流追蹤",
                    "weight": "bold",
                    "size": "lg",
                    "color": "#1DB446",
                },
                {
                    "type": "text",
                    "text": tracking_no,
                    "size": "md",
                    "color": "#333333",
                    "weight": "bold",
                }
            ]
        },
        {"type": "separator"},
        {
            "type": "box",
            "layout": "vertical",
            "margin": "md",
            "spacing": "md",
            "contents": rows,
        }
    ]
    
    # 加上截斷提示
    if total_events > max_events:
        body_contents.append({
            "type": "text",
            "text": f"↓ 顯示最新 {max_events} 筆（共 {total_events} 筆）",
            "size": "xs",
            "color": "#999999",
            "align": "center",
            "margin": "md"
        })
    
    # 加上官網查詢按鈕
    body_contents.append({
        "type": "button",
        "style": "link",
        "height": "sm",
        "margin": "lg",
        "action": {
            "type": "uri",
            "label": "🔍 官網查看完整記錄",
            "uri": "https://postserv.post.gov.tw/pstmail/main_mail.html"
        }
    })

    return {
        "type": "flex",
        "altText": f"📬 郵件 {tracking_no} 追蹤",
        "contents": {
            "type": "bubble",
            "body": {
                "type": "box",
                "layout": "vertical",
                "spacing": "md",
                "contents": body_contents
            }
        }
    }

