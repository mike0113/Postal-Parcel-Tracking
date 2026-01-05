# 📦 Chunghwa Post Tracker Bot (中華郵政物流小幫手)

這是一個基於 Python Flask 與 LINE Messaging API 開發的智慧物流查詢機器人。使用者只需在 LINE 聊天室輸入郵件號碼，即可獲得精美的物流狀態卡片，無需開啟瀏覽器或輸入驗證碼。

## 📱 立即試用

歡迎加入 LINE 好友直接測試功能：

* **LINE ID**: `@634cslkd`
* **使用方式**: 加入好友後，直接在聊天視窗輸入 **14** 或 **20** 碼的郵件查詢號碼（例如：`986634...`），系統即會自動回覆最新物流資訊。

## ✨ 主要功能

* **免驗證碼查詢**: 透過分析 API 直接獲取資料，使用者不需要輸入圖形驗證碼。
* **精美 Flex Message**: 使用 LINE Flex Message 介面，以時間軸方式呈現物流進度。
* **狀態視覺化**: 最新狀態以綠色高亮顯示，並自動判斷時間格式，讓資訊一目瞭然。
* **容錯機制**: 自動過濾非物流單號的訊息，並針對查詢失敗提供友善提示。

## 🛠️ 技術架構

* **Backend**: Python Flask
* **Interface**: LINE Messaging API (Flex Message)
* **Crawler**: `requests` (模擬 POST 請求), `json` 解析
* **Deployment**: 支援 Render / Railway / Heroku

## 🚀 安裝與執行

如果你想在本地端運行此專案：

1.  **安裝依賴套件**
    ```bash
    pip install -r requirements.txt
    ```

2.  **設定環境變數**
    請在專案目錄下設定以下變數（或使用 `.env`）：
    * `CHANNEL_SECRET`: 你的 LINE Channel Secret
    * `CHANNEL_ACCESS_TOKEN`: 你的 LINE Channel Access Token

3.  **啟動伺服器**
    ```bash
    python app.py
    ```

4.  **設定 Webhook**
    使用 `ngrok` 將本地 5000 port 對外開放，並將 URL 填入 LINE Developer Console。
    ```bash
    ngrok http 5000
    ```

## 📂 專案結構

* `app.py`: Flask 主程式與 Webhook 入口
* `crawler.py`: 負責向中華郵政 API 發送請求並解析 JSON 回傳值
* `flex_builder.py`: 負責將解析後的資料組裝成 LINE Flex Message JSON
* `requirements.txt`: 專案依賴清單

---
Created by [你的名字] | 2026