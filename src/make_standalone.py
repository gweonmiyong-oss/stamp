#!/usr/bin/env python3
"""홈페이지 stamp.html → 독립 HTTPS 페이지(gweonmiyong-oss.github.io/stamp/) 사본 생성.

build.py 로 만든 work_tmp/nmelab-homepage/stamp.html 을 읽어,
이 페이지만의 canonical·og:url·JSON-LD url 과 헤더/푸터 링크만 바꿔
work_tmp/stamp-gh-pages/index.html 로 씁니다. (앱 본문·스크립트는 그대로)
"""
import re, pathlib

ROOT = pathlib.Path('/workspace')
SRC = ROOT / 'work_tmp/nmelab-homepage/stamp.html'
OUT = ROOT / 'work_tmp/stamp-gh-pages/index.html'
STANDALONE = 'https://gweonmiyong-oss.github.io/stamp/'

html = SRC.read_text(encoding='utf-8')

# 사이트 안 상대 링크(홈페이지 안에서만 뜻이 있음) → 절대 주소
html = re.sub(r'href="index\.html(#[^"]*)?"',
              lambda m: 'href="https://www.nmelab.co.kr/' + (m.group(1) or '') + '"',
              html)
html = html.replace('href="stamp.html"', 'href="./"')
# 이 페이지 자신의 주소
html = html.replace('https://www.nmelab.co.kr/stamp.html', STANDALONE)

OUT.write_text(html, encoding='utf-8')
print(OUT, len(html), 'chars')
for pat in ('canonical', 'og:url', '"url"'):
    for line in html.splitlines():
        if pat in line and ('nmelab.co.kr/stamp' + '.html' in line or 'github.io/stamp' in line):
            print('  ', line.strip())
