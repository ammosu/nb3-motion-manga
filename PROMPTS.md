# 全部 prompt

## 1. 主圖：Codex CLI（`codex exec`，內建生圖，1536×1024）

見 [logs/master_prompt.txt](logs/master_prompt.txt)。重點是**只畫場景與角色**，不畫特寫格、對白框和文字，並預先留空：
- 右上角約 30%×35% 只放天空（之後蓋特寫格）
- 最下方約 15% 只放水面（之後蓋眼睛特寫條）
- 石獅頭與少女頭之間留天空（放對白框）
- 石獅、少女、前景物互不重疊

## 2. 拆層：Google AI Studio · Nano Banana 3

設定：Images only、3:2、2K（輸出 2496×1664）、Background = Transparent、Thinking = High、關閉 Google 搜尋。上傳主圖後：

```
Layer decomposition for a 2.5D parallax animation. Split the attached illustration into separate transparent RGBA layers, one image per layer, ordered from back to front. Every layer must keep the exact same canvas size and keep every pixel at exactly the same position and scale as the attached image (pixel-aligned, no moving, rescaling or recropping). Repaint the areas hidden behind front layers so each back layer is complete.
Layers:
1. Background: sky, sunset clouds, distant temple and the two rows of red-brick street houses, utility poles and the flood water surface, with the stone lion, the girl, the bus and the floating shrine palanquin removed and the area behind them repainted (fully opaque).
2. The giant stone guardian lion only (including the water splashing at its base).
3. The half-submerged red-and-white bus only.
4. The girl in the yellow raincoat with her red paper lantern only.
5. The floating broken shrine palanquin in the bottom-right only.
```

結果：一次回 4 張透明 PNG（石獅、公車、少女、神轎），**沒有背景層**。4 張跟主圖的位移都是 0 px（`scripts/align_check.py`）。

背景另外要（Background 改 Opaque，輸出 JPEG）：

```
Now output ONLY the background layer (layer 1) as one fully opaque image, using the attached image in my FIRST message as the exact reference. Keep the exact same canvas size and keep every remaining pixel at exactly the same position and scale (pixel-aligned, no moving, rescaling or recropping). Remove the giant stone lion, the girl with the lantern, the half-submerged bus and the floating shrine palanquin, and repaint everything that was behind them: continue the red-brick arcade street houses on the left side, the sunset sky, and the calm flood water surface with its sunset reflections. Also remove their reflections and ripples in the water. Keep the sky, clouds, distant temple, the right-side street houses, the utility poles and wires exactly as they are.
```

## 3. 特寫格：同一個對話、16:9、Opaque

**臉**
```
New separate image, not a layer: a close-up manga panel of the SAME girl from the attached image in my FIRST message (same face, short messy black hair, yellow raincoat, same anime cel-shading and sunset lighting). Tight close-up of her face from the nose down to the collar of the raincoat, lit warm orange from the sunset and faintly cyan from the left, lips slightly parted in shock, a small puff of breath, a drop of rainwater on her cheek. Leave empty space in the upper-left quarter (soft sky) for a speech bubble that will be added later. No text, no speech bubbles, no panel border, no watermark.
```
**手**
```
New separate image, not a layer: a close-up manga panel in the same style as the attached image in my FIRST message (same anime cel-shading, same sunset palette). Extreme close-up of the girl's right hand in the yellow raincoat sleeve gripping the bamboo handle of the glowing red paper lantern; her knuckles are tense and the hand is trembling (small manga shake lines around the hand), the lantern glow lights her fingers warm red, flood water with sunset reflections blurred in the background. No text, no speech bubbles, no panel border, no watermark.
```
**石獅的眼睛**
```
New separate image, not a layer: a wide cinematic close-up manga panel in the same style as the attached image in my FIRST message (same anime cel-shading, same sunset palette). Extreme close-up of the giant stone guardian lion's right eye and the curly stone mane around it, filling the frame horizontally: weathered grey stone with moss and fine cracks, the eye glowing bright cyan-blue with light leaking from the cracks, tiny reflection of a small yellow figure in the glowing eye. Compose all important content within the middle horizontal band (the top and bottom 25% will be cropped). No text, no speech bubbles, no panel border, no watermark.
```

### 手（v2，採用）

v1（`panels/mm_panel2_v1_wrong_hand.jpg`）畫錯手：手臂從畫面左邊水平伸出、從上方抓提把，跟主圖「右手垂在身側勾著提把」對不上。
v2 開新對話，除了主圖之外再附一張從主圖裁出的手部放大圖（`panels/ref_hand_crop.png`），並寫清楚是哪隻手、手臂從哪裡進畫面：

```
Image 1 is the full scene; image 2 is a zoomed crop of the girl's hand from image 1. Draw a new close-up manga panel (same anime cel-shading, same sunset palette) of EXACTLY that hand and pose from image 2: it is the girl's RIGHT hand, hanging straight down at her side next to her thigh (the arm comes down from the TOP of the frame, not from the side), the yellow raincoat sleeve with its elastic cuff at the top, the hand relaxed downward with the fingers hooked through the thin cord / handle loop from which the red paper lantern hangs straight down below the hand. Same viewpoint as image 2 (seen from the front, slightly from her right side): the back of the hand faces the viewer and the thumb is on the side toward her body. The fingers are tense and trembling (small manga shake lines around the hand), the glowing lantern lights the fingers warm red, a bit of her blue shorts and leg is visible at the edge, blurred flood water with sunset reflections in the background. Landscape 16:9 framing with the hand and the top of the lantern centered. No text, no speech bubbles, no panel border, no watermark.
```
