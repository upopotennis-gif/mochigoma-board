#!/usr/bin/env python3
"""持ち駒検討ボードを作る。app.html（ページ本体）を包んで index.html を書く。
案のデータと同期の鍵はここには入れない（案は Firebase に暗号で置き、鍵は専用リンクが持つ）。
"""
import pathlib, time

ROOT = pathlib.Path(__file__).parent
ver = time.strftime('%Y%m%d%H%M')
app = (ROOT / 'app.html').read_text(encoding='utf-8')
head = ('<!doctype html><html lang="ja"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<meta name="robots" content="noindex,nofollow">'
        '<style>:root{color-scheme:light}body{margin:0;font:14px system-ui}img{max-width:100%}[hidden]{display:none!important}</style>'
        f'</head><body><!-- {ver} -->\n')
(ROOT / 'index.html').write_text(head + app + '\n</body></html>\n', encoding='utf-8')
print('ok', ver)
