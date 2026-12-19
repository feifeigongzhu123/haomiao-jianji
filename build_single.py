# -*- coding: utf-8 -*-
"""把 index.html + vendor/ 引擎打包成一个离线单文件 HTML（不联网也能用）。"""
import base64, os, sys

here = os.path.dirname(os.path.abspath(__file__))
out_name = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'dist', '视频剪辑_离线单文件.html')
os.makedirs(os.path.dirname(os.path.abspath(out_name)), exist_ok=True)

idx = open(os.path.join(here, 'index.html'), encoding='utf-8').read()
core_js = open(os.path.join(here, 'vendor', 'ffmpeg-core.js'), encoding='utf-8').read()
gz = open(os.path.join(here, 'vendor', 'ffmpeg-core.wasm.gz'), 'rb').read()
b64 = base64.b64encode(gz).decode('ascii')

if '</script' in core_js.lower():
    print('ERROR: </script found in ffmpeg-core.js'); sys.exit(1)
assert '</body>' in idx

inject = ('<script type="text/plain" id="core-js">' + core_js + '</script>\n'
          '<script type="text/plain" id="wasm-gz-b64">' + b64 + '</script>\n</body>')
out = idx.replace('</body>', inject)
open(out_name, 'w', encoding='utf-8').write(out)
print('written', out_name, len(out), 'chars')
