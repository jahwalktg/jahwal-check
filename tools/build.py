# -*- coding: utf-8 -*-
"""index.src.html + defs.json → index.html (문항 정의를 페이지 안에 넣어 파일 하나로도 동작)
사용: python tools/build.py   (확인표도구 폴더에서)
개정안이 바뀌면 defs.json만 고치고 다시 실행."""
import json, os
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(here, 'tools', 'index.src.html'), encoding='utf-8').read()
defs = json.load(open(os.path.join(here, 'defs.json'), encoding='utf-8'))
mx = round(sum(q['w'] * 5 for q in defs['core']), 6)
assert mx == 100, f'만점이 {mx}점입니다(가중치 확인)'
out = src.replace('__DEFS__', json.dumps(defs, ensure_ascii=False).replace('</', '<\\/'))
open(os.path.join(here, 'index.html'), 'w', encoding='utf-8', newline='\n').write(out)
print('index.html', len(out), '자')
