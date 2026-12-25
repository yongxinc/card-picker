# 刷哪張卡

選你在的店，看看刷哪張信用卡最划算。純靜態網頁，不需要伺服器，也不收集個人資料。

## 部署到 GitHub Pages

1. 把這個資料夾裡的所有檔案放到專案的最上層。
2. 到 Settings → Pages，Source 選 **Deploy from a branch**，Branch 選 `main`、資料夾選 `/ (root)`，按 Save。
3. 等一兩分鐘，網址是 `https://你的帳號.github.io/專案名稱/`。

## 更新資料

1. 改 `tools/build_cards.py`（不要直接改 `cards.json`）。
2. 執行 `python3 tools/build_cards.py`，程式會檢查地點和條件有沒有寫錯。
3. commit 並 push。

## 檔案

| 檔案 | 用途 |
|---|---|
| `index.html` | 畫面與計算 |
| `cards.json` | 信用卡回饋資料（由下面的程式產生） |
| `tools/build_cards.py` | 資料原稿，改完執行 `python3 tools/build_cards.py` |
| `manifest.webmanifest`、`sw.js`、`icon-*.png` | 手機桌面圖示與離線使用 |

## 說明

資料整理自銀行官網與公開網站，權益會變動，刷卡前請以發卡銀行公告為準。內容只比較回饋，不是辦卡或理財建議。卡面是示意圖，與各銀行無關。
