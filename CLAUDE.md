# 持ち駒検討ボード

国語科の次年度の持ち駒（誰がどの授業を何コマ持つか）を、案をいくつも作って点検・見比べするページ。同僚と使う。

- 公開URL: https://upopotennis-gif.github.io/mochigoma-board/
- リポジトリ: upopotennis-gif/mochigoma-board（公開。push は SSH）
- Claude のアーティファクト版（共有保存つき）: https://claude.ai/artifact/UtUa4BuShQDPhtrQpE5bRD … app.html をそのまま公開したもの

## 作り
- `app.html` … ページ本体。直すのはここ。先生の名前は入れない（授業の一覧＝教育課程だけ）
- `source/plans.json` … 先生の名前が入った最初のデータの控え（公開しない。.gitignore 済み。ページでは使っていない）
- `build.py` … app.html を包んで `index.html` を作るだけ
- **2026-12-13 本人の決定：普通のURLを開くだけで、誰でも名前入りの案を見て編集できる**（生徒・校外にも見えると説明したうえで選択）。合言葉・専用リンクは廃止。保存場所と鍵は app.html の `PUBLIC` に書いてある（公開）
- 同期の保存先は喫茶レジ・戦績ノートと同じ Firebase kissa-register（匿名認証）の `events/mg-<部屋番号>/state/board`。案は端末で AES-GCM の暗号にしてから送る（保存先に名前は平文で残らない）。同じ案を同時に動かすと後の保存で上書き
- つながない端末は localStorage だけに保存。「書き出す／読み込む」でも受け渡せる
- 前の保存場所は使っていない。その番号と鍵はどこにも書かない
- 誰でも消せるので、控えを `source/` に残す（「書き出す」の文字列か JSON。「読み込む」で戻せる）。公開をやめるときは保存場所と鍵を作り替える

## 更新
`python3 build.py` → `git add -A && git commit -m "<何を直したか>" && git push`
index.html は生成物なので手で直さない。

## データの出どころ
最初の案「R8（2026年度）現行」は Classroom（2026_国語科_教員）の「R8年度時間割案・講師時間数」（2026 時間割案.pdf、R8年度国語科講師時間数）から転記。
