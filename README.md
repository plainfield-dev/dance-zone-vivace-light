# Dance zone VIVACE — 文字を減らした版（light）

スタイルC（`dance-zone-vivace-mature`）の見た目（モノクロ・シルバー×白、実物ロゴ、音符の演出）を引き継ぎつつ、文章を絞ったバージョンです。

公開URL: https://plainfield-dev.github.io/dance-zone-vivace-light/

## ページ
index / lesson / schedule / faq / access / trial（体験の流れ）。下部固定バーからLINE予約・体験の流れ・電話へいつでも移動できます。

## デザイン
- 写真はすべて大きな角丸またはアーチ型（四角の写真なし）。
- **ボタン音・BGMはこの版では後回しにしており、移植していません。**
- トップの「お客様の声」は短い見出しの言葉のみ（本文なし）。属性は「40代・女性」のみ表示。実際の声・属性が決まったら build.py の該当箇所を更新してください。

## 編集
`build.py` からHTMLを生成します（`python3 build.py`）。

## フォント
Google Fonts の Zen Maru Gothic（丸ゴシック）を見出し・本文・ボタン・キャプションすべてに使用。未読込時は Hiragino Maru Gothic ProN / Yu Gothic Medium / Meiryo にフォールバック。

## Instagram
公式 [@vivacedancezone](https://www.instagram.com/vivacedancezone/) へのリンクをトップ（体験入口付近）と全ページのフッターに配置。
