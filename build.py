#!/usr/bin/env python3
"""Generates the static pages of the 'light' (less text) VIVACE site."""
LINE = "https://line.me/R/ti/p/@dancezonevivace"
TEL = "tel:08043920798"
MAP = "https://www.google.com/maps/search/?api=1&query=%E5%85%B5%E5%BA%AB%E7%9C%8C%E6%98%8E%E7%9F%B3%E5%B8%82%E5%A4%A7%E4%B9%85%E4%BF%9D%E7%94%BA%E9%A7%85%E5%89%8D1%E4%B8%81%E7%9B%AE11-8"
NAV = [("index", "ホーム"), ("lesson", "レッスン"), ("schedule", "スケジュール"),
       ("faq", "ご質問"), ("access", "アクセス"), ("trial", "体験の流れ")]
PETALS = "".join(f'<i class="{c}" style="--x:{x}%;--d:{d}s;--s:{s}rem"></i>' for x, d, s, c in
                 [(5, 1, 1.1, "pt"), (18, 5, .9, "lf"), (34, 8, 1.2, "pt"), (55, 2.5, 1, "lf"), (72, 6.5, 1.1, "pt"), (92, 3.5, .9, "lf")])
NOTES = "".join(f'<span style="--x:{x}%;--d:{d}s;--s:{s}rem">{n}</span>' for x, d, s, n in
                [(8, 0, 1.6, "♪"), (24, 3, 1.2, "♫"), (46, 6, 1.8, "♪"), (66, 1.5, 1.3, "♫"), (86, 4.5, 1.6, "♪")])


def page(key, title, desc, body, hero=False):
    nav = "".join(f'<a href="./{k}.html"{" aria-current=page" if k == key else ""}>{t}</a>' for k, t in NAV)
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}｜Dance zone VIVACE</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#23262a">
<link rel="icon" href="./assets/images/favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@400;500;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="./css/tokens.css">
<link rel="stylesheet" href="./css/light.css">
</head>
<body>
<header class="hd"><div class="wrap hd-in">
<a class="brand" href="./index.html" aria-label="Dance zone VIVACE トップ"><img src="./assets/images/vivace-mark-black.png" width="46" height="40" alt=""><span>VIVACE</span></a>
<nav class="gnav" aria-label="メインメニュー">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer class="ft"><div class="wrap">
<img class="ft-logo" src="./assets/images/vivace-mark-white.png" width="84" height="74" alt="">
<p class="ft-name">Dance zone VIVACE</p>
<p>〒674-0058 兵庫県明石市大久保町駅前1丁目11-8 水田ビル3F</p>
<p>10:00〜21:00 ／ 日曜定休 ／ <a href="{TEL}">080-4392-0798</a></p>
<p><a class="ig" href="https://www.instagram.com/vivacedancezone/" target="_blank" rel="noopener">Instagram @vivacedancezone</a></p>
<p class="small">※この版ではボタン音・BGMは付けていません</p>
</div></footer>
<div class="fix" aria-label="かんたん連絡">
<a class="btn line" href="{LINE}" target="_blank" rel="noopener">LINEで体験予約</a>
<a class="btn ghost" href="./trial.html">体験の流れ</a>
<a class="btn ghost" href="{TEL}">電話</a>
</div>
</body>
</html>
"""


def hero(en, h1):
    return f'<section class="phero"><div class="wrap"><span class="en">{en}</span><h1>{h1}</h1></div></section>'


pages = {}

pages["index"] = page("index", "明石・大久保の社交ダンス教室", "明石・JR大久保駅徒歩2分の社交ダンス教室。40分無料体験、入会金・月会費なし。", f"""
<section class="top">
<div class="notes" aria-hidden="true">{NOTES}{PETALS}</div>
<div class="wrap top-in">
<div class="top-txt">
<img class="logo" src="./assets/images/vivace-logo-black.png" width="900" height="1122" alt="Dance zone VIVACE ロゴ">
<h1>踊ると、<br>笑顔になる。</h1>
<p class="chips"><span>40分 無料体験</span><span>入会金・月会費なし</span></p>
<p><a class="btn line" href="./trial.html">体験レッスンへ</a></p>
<p class="igrow"><a class="ig" href="https://www.instagram.com/vivacedancezone/" target="_blank" rel="noopener">Instagram @vivacedancezone</a></p>
</div>
<div class="arch"><img src="./assets/images/hero-hold.jpg" width="1200" height="1050" alt="手を取り合って踊る講師ペア"></div>
</div>
</section>

<section class="sec mist"><div class="wrap">
<h2><i class="orn" aria-hidden="true"></i>雰囲気</h2>
<div class="photos collage">
<figure><img class="ph" src="./assets/images/real-dance-studio.jpg" width="1100" height="791" alt="明るいスタジオで踊る様子" loading="lazy"><figcaption>明るいスタジオ</figcaption></figure>
<figure><img class="ph arch-s" src="./assets/images/real-group-smile.jpg" width="1100" height="733" alt="グループで笑うレッスン風景" loading="lazy"><figcaption>みんなで笑顔</figcaption></figure>
<figure><img class="ph" src="./assets/images/reason-beginner.jpg" width="1000" height="712" alt="初めての方と講師が手を取り合う様子" loading="lazy"><figcaption>はじめてでも安心</figcaption></figure>
</div>
</div></section>

<section class="sec"><div class="wrap">
<h2><i class="orn" aria-hidden="true"></i>料金の目安</h2>
<ul class="prices">
<li><span>入門</span><b>2,250円<small>／25分</small></b></li>
<li><span>初心者</span><b>2,700円<small>／25分</small></b></li>
<li><span>個人</span><b>4,200円〜<small>（ジャスミヤ）</small></b><b>4,500円〜<small>（三上哲史）</small></b></li>
<li><span>グループ</span><b>1,500円〜</b></li>
<li class="free"><span>体験</span><b>40分 無料</b></li>
</ul>
<p class="tag">入会金・月会費なし</p>
<p class="more"><a href="./lesson.html">レッスンを見る →</a></p>
</div></section>

<section class="sec mist"><div class="wrap">
<h2><i class="orn" aria-hidden="true"></i>お客様の声</h2>
<p class="sub">Google口コミより　★5.0（15件）</p>
<div class="voices">
<blockquote><p>感動❤️ スタジオも綺麗で、駅近だから通いやすいと思います！</p><cite>Setsuko　★5</cite></blockquote>
<blockquote><p>若くてオシャレな先生お二人が、気さくで優しい空気の空間を感じさせてくださいます。</p><cite>優子　★5</cite></blockquote>
<blockquote><p>先生方もとても親切で、初めての私でも楽しくダンスの練習ができました！</p><cite>りか　★5</cite></blockquote>
</div>
</div></section>

<section class="sec"><div class="wrap two">
<figure class="ph-wrap tilt"><img class="ph arch-s" src="./assets/images/access-entrance.jpg" width="675" height="900" alt="スタジオの入口" loading="lazy"><figcaption>ここが入口</figcaption></figure>
<div>
<h2><i class="orn" aria-hidden="true"></i>場所・アクセス</h2>
<p class="big">JR大久保駅 徒歩2分</p>
<p>〒674-0058 兵庫県明石市大久保町駅前1丁目11-8 水田ビル3F</p>
<p>10:00〜21:00 ／ 日曜定休</p>
<p class="more"><a href="./access.html">アクセスの詳細 →</a></p>
</div>
</div></section>

<section class="cta"><div class="wrap">
<h2><i class="orn" aria-hidden="true"></i>まずは40分、無料で。</h2>
<p><a class="btn line" href="./trial.html">体験レッスンの流れ</a> <a class="btn light" href="{LINE}" target="_blank" rel="noopener">LINEで予約</a></p>
</div></section>
""")

pages["lesson"] = page("lesson", "レッスン", "Dance zone VIVACEのレッスンと料金の目安。", hero("LESSON", "レッスン") + f"""
<section class="sec"><div class="wrap">
<div class="cards">
<article class="card"><h3>入門</h3><p class="pr">2,250円<small>／25分</small></p></article>
<article class="card"><h3>初心者</h3><p class="pr">2,700円<small>／25分</small></p></article>
<article class="card"><h3>個人レッスン</h3><p class="pr">4,200円〜<small>ジャスミヤ</small></p><p class="pr">4,500円〜<small>三上哲史</small></p></article>
<article class="card"><h3>グループ</h3><p class="pr">1,500円〜</p></article>
<article class="card free"><h3>体験</h3><p class="pr">40分 無料</p></article>
</div>
<p class="tag">入会金・月会費なし</p>
</div></section>

<section class="sec mist"><div class="wrap">
<h2><i class="orn" aria-hidden="true"></i>ご新規様割</h2>
<p class="sub">経験者で、初めての方</p>
<div class="cards two-c">
<article class="card"><h3>個人</h3><p class="pr">30%オフ</p></article>
<article class="card"><h3>グループクラス</h3><p class="pr">40%オフ</p></article>
</div>
</div></section>

<section class="sec"><div class="wrap">
<h2><i class="orn" aria-hidden="true"></i>先生</h2>
<div class="photos two-p collage2">
<figure><img class="ph arch-s" src="./assets/images/instructor-jasmiya.jpg" width="630" height="900" alt="ジャスミヤ先生" loading="lazy"><figcaption>ジャスミヤ</figcaption></figure>
<figure><img class="ph arch-s" src="./assets/images/instructor-mikami.jpg" width="630" height="900" alt="三上哲史先生" loading="lazy"><figcaption>三上哲史</figcaption></figure>
</div>
<p class="more"><a href="./schedule.html">スケジュール →</a>　<a href="./trial.html">体験の流れ →</a></p>
</div></section>
""")

pages["schedule"] = page("schedule", "スケジュール", "Dance zone VIVACEのスケジュール。", hero("SCHEDULE", "スケジュール") + """
<section class="sec"><div class="wrap">
<div class="sched">
<div class="row"><b>水曜</b><div><p><span>入門</span> 19:00〜19:50</p><p><span>初心者</span> 20:00〜20:50</p></div></div>
<div class="row"><b>木曜</b><div><p><span>個人</span></p></div></div>
<div class="row"><b>木・金・土</b><div><p><span>個人とグループ</span></p></div></div>
<div class="row"><b>土曜</b><div><p><span>入門</span> 13:00〜13:50</p><p><span>初心者</span> 14:00〜14:50</p></div></div>
</div>
<p class="tag">年末年始 12/29〜1/3 お休み</p>
<p class="note">営業時間 10:00〜21:00 ／ 日曜定休</p>
<p class="more"><a href="./trial.html">体験の流れ →</a></p>
</div></section>
""")

faqs = [
    ("体験は無料ですか？", "40分、無料です。入会金・月会費もありません。"),
    ("定休日は？", "日曜です。営業時間は10:00〜21:00。"),
    ("どこにありますか？", "JR大久保駅から徒歩2分、水田ビル3Fです。"),
    ("予約は？", "LINE（@dancezonevivace）か、お電話（080-4392-0798）で。"),
]
pages["faq"] = page("faq", "よくあるご質問", "Dance zone VIVACEのよくあるご質問。", hero("FAQ", "ご質問") + "<section class=\"sec\"><div class=\"wrap narrow\">" +
                    "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs) +
                    '<div class="photos two-p collage2"><figure><img class="ph arch-s" src="./assets/images/reason-beginner.jpg" width="1000" height="712" alt="初めての方と講師が手を取り合う様子" loading="lazy"><figcaption>はじめてでも</figcaption></figure></div>'+f'<p class="more">ほかのことは <a href="{LINE}" target="_blank" rel="noopener">LINE</a> か <a href="{TEL}">電話</a> で。</p></div></section>')

pages["access"] = page("access", "アクセス", "Dance zone VIVACEへのアクセス。", hero("ACCESS", "アクセス") + f"""
<section class="sec"><div class="wrap two">
<figure class="ph-wrap tilt"><img class="ph arch-s" src="./assets/images/access-entrance.jpg" width="675" height="900" alt="スタジオの入口"><figcaption>ここが入口</figcaption></figure>
<div>
<p class="big">JR大久保駅 徒歩2分</p>
<dl class="info">
<dt>住所</dt><dd>〒674-0058<br>兵庫県明石市大久保町駅前1丁目11-8 水田ビル3F</dd>
<dt>営業時間</dt><dd>10:00〜21:00</dd>
<dt>定休日</dt><dd>日曜</dd>
<dt>電話</dt><dd><a href="{TEL}">080-4392-0798</a></dd>
<dt>LINE</dt><dd><a href="{LINE}" target="_blank" rel="noopener">@dancezonevivace</a></dd>
</dl>
<p><a class="btn dark" href="{MAP}" target="_blank" rel="noopener">地図アプリで開く</a></p>
</div>
</div></section>
<section class="sec mist"><div class="wrap">
<figure class="mapfig"><img class="ph map" src="./assets/svg/access-map.svg" width="640" height="440" alt="JR大久保駅からスタジオまでの道順イメージ（縮尺なし）" loading="lazy"><figcaption>駅から2分</figcaption></figure>
</div></section>
""")

pages["trial"] = page("trial", "体験レッスンの流れ", "40分無料体験レッスンの流れ。", hero("TRIAL", "体験の流れ") + f"""
<section class="sec"><div class="wrap">
<p class="chips c"><span>40分 無料</span><span>入会金・月会費なし</span></p>
<ol class="steps">
<li><b>1</b><div><h3>LINEか電話で予約</h3><p>@dancezonevivace ／ 080-4392-0798</p></div></li>
<li><b>2</b><div><h3>スタジオへ</h3><p>JR大久保駅 徒歩2分</p></div></li>
<li><b>3</b><div><h3>40分、踊ってみる</h3></div></li>
</ol>
<div class="photos two-p collage2"><figure><img class="ph arch-s" src="./assets/images/hero-joy.jpg" width="1200" height="836" alt="楽しそうに踊る様子" loading="lazy"><figcaption>たのしい40分</figcaption></figure><figure><img class="ph" src="./assets/images/real-group-smile.jpg" width="1100" height="733" alt="グループで笑うレッスン風景" loading="lazy"><figcaption>みんなで笑顔</figcaption></figure></div>
<p class="c"><a class="btn line" href="{LINE}" target="_blank" rel="noopener">LINEで予約</a></p>
</div></section>
""")

for k, v in pages.items():
    open(f"{k}.html", "w", encoding="utf-8").write(v)
print("ok")
