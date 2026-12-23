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
# 「궁금한 점 찾기」(qna/)가 같은 매뉴얼 요약·일정·서식 목록을 쓰도록 내보냄 — qna/manual.js는 직접 고치지 말 것
a = src.index('var MAN = ['); b = src.index('var manCat')
js = '/* 자동 생성: python tools/build.py — 고칠 때는 tools/index.src.html의 MAN·CAL·FORMS를 고치고 다시 빌드 */\n' + src[a:b].replace('\r\n', '\n')
open(os.path.join(here, 'qna', 'manual.js'), 'w', encoding='utf-8', newline='\n').write(js)
print('qna/manual.js', len(js), '자')
