# Taiwan Movie Guide Agent (台灣電影小助手)

這是一個基於 Google ADK 構建的台灣電影資訊助理。它可以幫助您查詢目前上映中的電影、搜尋電影詳情以及查詢各地的戲院場次。

This is a Taiwan Movie Information Agent built with Google ADK. It helps you find currently playing movies, search for movie details, and check showtimes across different cities in Taiwan.

## ✨ 功能 (Features)

- 🎬 **查詢上映中電影** (Get Now Playing)
- 🔍 **搜尋電影** (Search Movies)
- ℹ️ **電影詳情與劇情** (Movie Info & Plot)
- ⏰ **戲院場次查詢** (Check Showtimes)

## 🛠 安裝與設定 (Setup)

1. **取得 Google AI API Key**:
   至 [Google AI Studio](https://aistudio.google.com/) 取得您的 API Key。

2. **設定環境變數**:
   在專案根目錄建立 `.env` 檔案：
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

3. **安裝依賴**:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 執行方式 (Usage)

### 使用 Web UI (推薦)
```bash
make dev
# 或者
adk web . --port 8000
```
開啟瀏覽器訪問 `http://localhost:8000` 即可與助理對話。

### 使用 Docker
```bash
make build
make run
```

### 使用 CLI
```bash
make test
```

## 🗄 專案結構 (Project Structure)
- `tw_movie/`: 核心代碼包
  - `agent.py`: 定義 ADK Agent
  - `tools.py`: 爬蟲工具函數 (Scraping Yahoo Movies)
- `Dockerfile`: 容器化配置
- `Makefile`: 便捷指令

## 📝 備註 (Notes)
本工具資料來源為 Yahoo! 奇摩電影，僅供學習與個人使用。
Data source: Yahoo! Movies Taiwan. For educational and personal use only.
