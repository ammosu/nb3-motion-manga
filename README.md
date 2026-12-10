# NB3 Motion Manga：一張圖拆成 9 層的動態漫畫

先用 Codex CLI 生成一張漫畫主場景，再交給 Google AI Studio 的 Nano Banana 3（NB3）拆成像素對齊的透明圖層並補畫背景，另外生成 3 張特寫格。最後在瀏覽器裡用 CSS 3D 疊成 2.5D：做鏡頭視差、特寫格滑入、對白逐字出現，片尾把圖層拆開展示。

![](out/preview.gif)

完整影片：[out/motion_manga.mp4](out/motion_manga.mp4)（1920×1080、20 秒）

這個流程參考 X 上 [@Naoya_Hishida](https://x.com/Naoya_Hishida/status/2130919203079348308) 的「8-Layer Native RGBA Depth Stack」展示。題材、角色、圖片與程式都是原創。

## 流程

| 步驟 | 工具 | 產出 |
|---|---|---|
| 1. 主圖 | Codex CLI 內建生圖 | `master/master_v1.png`（1536×1024）：只畫場景與角色，預留特寫格與對白框的空位 |
| 2. 拆層 | NB3 原生 layer decomposition | `layers/decomp1/mm_decomp_1–4.png`：石獅、公車、少女、神轎（2496×1664 透明 PNG） |
| 3. 背景 | NB3，同一個對話 | `layers/decomp1/mm_bg.jpg`：拿掉所有物件，補畫後方的街屋與水面倒影 |
| 4. 特寫格 | NB3，以主圖為參考 | `panels/mm_panel1–3.jpg`：臉、握燈籠的手、石獅的眼睛 |
| 5. 合成 | `player/index.html` | 9 層：5 層場景、1 層對白（HTML 真文字）、3 層特寫格 |
| 6. 錄影 | `scripts/render.py` | 時間由外部給，逐格截圖後交給 ffmpeg，每次輸出都一樣 |

全部 prompt 見 [PROMPTS.md](PROMPTS.md)。

## 結果

- **原生拆層可用**：一次就回 4 張透明 PNG，去背乾淨。用 `scripts/align_check.py` 在 ±12 px 內搜尋最佳位移，4 張都是 **0 px**。主圖是 Codex 畫的、尺寸也不同（1536 → 2496），對齊仍然成立。
- **背景層不會自動給**：要求 5 層只回 4 層，缺背景。另外下一個 prompt 要背景，補畫的街屋、水面倒影都接得上。
- **特寫格的角色一致**：臉、雨衣、燈籠、畫風都跟主圖一致；石獅的眼睛裡還映著穿黃雨衣的小人（prompt 有要求）。
- **文字不交給模型**：對白框與文字用 HTML 畫，字形正確、可以逐字打出，也能直接改台詞。
- **手的特寫第一次畫錯**：只用文字描述時，NB3 畫成手臂從側面水平伸出、從上方抓提把，跟主圖「右手垂在身側勾著提把」不符。改成另外附一張從主圖裁出的手部參考圖，並寫明是右手、手臂從畫面上方進來，第二次就對了（v1 保留在 `panels/mm_panel2_v1_wrong_hand.jpg`）。
- 生成次數：Codex 1 次；NB3 共 6 回合（拆層 1、背景 1、特寫格 3＋手重畫 1）。

## 怎麼跑

```bash
# 即時播放（直接開檔即可；?t=秒 可停在某一格）
xdg-open player/index.html

# 原始圖層 → player/assets（WebP）
python3 -I scripts/prep_assets.py

# 圖層對齊量測
python3 -I scripts/align_check.py master/master_v1.png layers/decomp1/mm_decomp_*.png

# 逐格算繪（需要 Chrome）
uv run --with playwright python -I scripts/render.py stills out/stills 1.5 6 14
uv run --with playwright python -I scripts/render.py video out/motion_manga.mp4 30
```

## 授權

程式碼以 MIT 授權釋出。圖片由 Codex（主圖）與 Nano Banana 3（圖層、特寫格）生成，為原創題材。
