# 104 每日職缺爬蟲

[![Run Test](https://github.com/AlienYukii/104crawler_yoookiiiizh/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/AlienYukii/104crawler_yoookiiiizh/actions/workflows/test.yml)

每天自動搜尋 104 人力銀行當天更新的 QA／SDET 職缺，整理成可篩選的網頁報告，並用 Telegram 和 Email 通知。

📊 **線上報告**：<https://alienyukii.github.io/104crawler_yoookiiiizh/>

> **目前使用範例資料。** 104 會拒絕自動化請求（HTTP 403），所以 `config.yaml` 的 `source` 設為 `sample`：讀取 `sample_data/jobs.json` 的虛構職缺，不寄 Email、不發 Telegram。

## 功能

- 依多組關鍵字與地區搜尋，同一個職缺只保留一筆
- 依地區優先順序排序：桃園市 > 新竹市 > 新竹縣 > 台北市 > 新北市
- 產生 CSV 和 HTML 報告，報告可依薪資、日期篩選，也能搜尋職缺或公司
- Telegram 每天通知，Email 每週五寄送
- 由 GitHub Actions 每天台灣時間 07:00 執行，報告部署到 GitHub Pages
- 以 pytest 測試排序與資料整理的核心邏輯

## 流程

```mermaid
flowchart LR
    A[config.yaml<br/>關鍵字與地區] --> B[crawler.py<br/>抓取、整理、去重]
    B --> C[app.py<br/>依地區排序、存 CSV]
    C --> D[reporter.py<br/>產生 HTML 報告]
    D --> E[notifier.py<br/>Telegram、Email]
    D --> F[GitHub Pages]
```

## 專案結構

| 檔案 | 用途 |
|---|---|
| `app.py` | 程式進入點，串起整個流程 |
| `crawler.py` | 呼叫 104 搜尋 API，整理職缺資料 |
| `reporter.py` | 薪資分級，產生 HTML 報告 |
| `notifier.py` | 發送 Telegram 和 Email |
| `config.yaml` | 搜尋條件與通知設定 |
| `sample_data/jobs.json` | 虛構的職缺資料，格式比照 104 API |
| `tests/` | pytest 單元測試 |
| `.github/workflows/daily_crawl.yml` | 每日排程 |
| `.github/workflows/test.yml` | 自動執行測試 |

## 在本機執行

需要 Python 3.11 以上。

```powershell
git clone https://github.com/AlienYukii/104crawler_yoookiiiizh.git
cd 104crawler_yoookiiiizh
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

macOS／Linux 啟動虛擬環境請改用 `source .venv/bin/activate`。

結果會存在 `results/`，用瀏覽器打開 `results/index.html` 就能看報告。

### 搜尋條件

修改 `config.yaml`：

| 設定 | 說明 |
|---|---|
| `source` | `sample` 用範例資料；`"104"` 實際連線 104 |
| `keywords` | 搜尋關鍵字 |
| `areas` | 搜尋地區，支援台北市、新北市、桃園市、新竹市、新竹縣 |
| `max_pages` | 每個關鍵字最多抓幾頁 |
| `today_only` | `true` 只留當天更新的職缺 |

### 通知（選填）

將 `.env.example` 複製成 `.env` 並填入資料，再把 `config.yaml` 的 `recipients` 改成自己的信箱。沒有設定的通知會自動略過。

| `.env` 變數 | GitHub Secret 名稱 | 說明 |
|---|---|---|
| `EMAIL_SENDER` | `EMAIL_SENDER` | 寄件的 Gmail 帳號 |
| `EMAIL_PASSWORD` | `GMSC` | Gmail 應用程式密碼 |
| `TELEGRAM_BOT_TOKEN` | `TELEGRAM_BOT_TOKEN` | Telegram Bot Token |
| `TELEGRAM_CHAT_ID` | `TELEGRAM_CHAT_ID` | 接收通知的 Chat ID |

## 測試

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

測試不會連到 104，也不會發送通知。每次 push 或開 Pull Request 時，GitHub Actions 會自動執行。

| 測試對象 | 測試內容 |
|---|---|
| `_location_rank` | 五個優先地區、其他地區、缺少地點 |
| `_parse_job` | 缺少欄位時的預設值、職缺連結不存在或為 `null` |
| `_salary_bucket` | 五條分級界線的邊界值，以及面議、時薪、年薪、薪資範圍 |
| `crawl_all` | 用範例資料測試職缺去重、`today_only` 日期過濾、`source` 設定錯誤時報錯 |

測試做法：

- **定預期值**：依需求決定結果
- **參數化測試**：用 `parametrize` 讓同一支測試跑多組資料，每組獨立回報結果
- **邊界值分析**：每條薪資界線都測「差一點」和「剛好」兩個值
- **異常資料**：外部 API 的格式無法控制，測試缺少欄位和空值

**測試找到的問題**：職缺連結為 `null` 時，`_parse_job` 會發生例外，使整批職缺都無法存檔和通知。先寫測試重現問題再修正，這支測試也保留下來，防止問題再次發生。

## 說明

本專案供個人求職與學習使用，與 104 人力銀行無關。104 網站或 API 改版時，爬蟲可能需要跟著調整。
