#!/usr/bin/env python3
"""도장·직인·사인 만들기 — 미니앱 + 홈페이지 페이지 생성 스크립트."""
import re, json, pathlib, sys

ROOT = pathlib.Path('/workspace')
SRC = ROOT / 'work_tmp/stamp-src/app.html'
OLD_STAMP = ROOT / 'work_tmp/nmelab-homepage/stamp.html'
BACKUP = ROOT / 'work_tmp/stamp-src/stamp_old.html'

tmpl = SRC.read_text(encoding='utf-8')
old = (BACKUP if BACKUP.exists() else OLD_STAMP).read_text(encoding='utf-8')

logo = re.search(r'src="(data:image/png;base64,[^"]{500,})"', old).group(1)
header = old[old.index('<header class="hd"'):old.index('</header>') + len('</header>')]
footer = old[old.index('<footer class="ft">'):old.index('</footer>') + len('</footer>')]
favicon = re.search(r'<link rel="icon"[^>]+>', old).group(0)

# ---------------------------------------------------------------- 글꼴 CSS
# 미니앱은 woff2 를 받지 못하므로(허용 형식: woff·ttf 등) 번들에는 woff 만 넣고,
# 홈페이지는 woff2 를 먼저 쓰고 woff 로 되돌릴 수 있게 합니다.
FONT_DEFS = [('Gungsuh', 'gungsuh'), ('East Sea Dokdo', 'dokdo'), ('Yeon Sung', 'yeonsung')]

def fonts_css(include_woff2):
    out = []
    for fam, slug in FONT_DEFS:
        src = (f'url("fonts/{slug}.woff2") format("woff2"), ' if include_woff2 else '') + f'url("fonts/{slug}.woff") format("woff")'
        out.append(f'@font-face{{font-family:"{fam}";src:{src};font-weight:400;font-style:normal;font-display:swap}}')
    return '\n'.join(out)

# ---------------------------------------------------------------- 미니앱
app_head = '''<title>도장 만들기</title>
<meta name="theme-color" content="#f7f4ec">
<meta name="description" content="도장·직인·사인을 만들어 투명 PNG로 저장하는 도구">'''

app_extra = '''
html,body{margin:0;padding:0;background:#f7f4ec}
body{-webkit-text-size-adjust:100%;overflow-x:hidden}
'''

app_html = (tmpl
    .replace('{{HTML_ATTR}}', ' lang="ko" data-wide')
    .replace('{{HEAD}}', app_head)
    .replace('{{ST_TOP}}', '0px')
    .replace('{{STYLE_EXTRA}}', app_extra)
    .replace('{{BODY_CLASS}}', 'st-body st-body--app')
    .replace('{{PAGE_TOP}}', '')
    .replace('{{PAGE_BOTTOM}}', '')
    .replace('{{DEFAULTS}}', json.dumps({"seal": "권미용", "jik": "뉴미디어교육연구소", "sign": "권미용"}, ensure_ascii=False))
    .replace('{{COPY_BTN}}', ''))

# ---------------------------------------------------------------- 홈페이지
site_head = f'''<title>도장 만들기 · 직인·사인 만들기 — 뉴미디어교육연구소</title>
<meta name="description" content="이름 도장(세로 막도장), 기관·단체 직인, 서명 사인을 브라우저에서 바로 만들어 배경이 투명한 PNG로 내려받는 무료 도구입니다. 테두리·색·투명도·글씨체를 고르고 1000×1000 고해상도로 저장하세요.">
<meta name="keywords" content="도장 만들기, 온라인 도장, 이름 도장, 막도장, 직인 만들기, 법인 인감, 기관 직인, 사인 만들기, 서명 만들기, 도장 생성기, 투명 PNG, 무료 도구, 뉴미디어교육연구소">
<meta name="author" content="뉴미디어교육연구소">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="https://www.nmelab.co.kr/stamp.html">
<meta property="og:type" content="website">
<meta property="og:site_name" content="뉴미디어교육연구소">
<meta property="og:title" content="도장 만들기 · 직인·사인 만들기">
<meta property="og:description" content="이름 도장·기관 직인·서명 사인을 브라우저에서 만들고 투명 PNG로 저장하세요. 설치 없이 무료.">
<meta property="og:url" content="https://www.nmelab.co.kr/stamp.html">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="도장 만들기 · 직인·사인 만들기">
<meta name="twitter:description" content="이름 도장·기관 직인·서명 사인을 브라우저에서 만들고 투명 PNG로 저장하세요.">
{favicon}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Do+Hyeon&family=Black+Han+Sans&family=Jua&family=Hanna&family=Kirang+Haerang&family=Hahmlet:wght@400;700&family=Nanum+Pen+Script&family=Nanum+Brush+Script&family=Gaegu:wght@400;700&display=swap">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "WebApplication",
  "name": "도장 만들기 · 직인·사인 만들기",
  "url": "https://www.nmelab.co.kr/stamp.html",
  "applicationCategory": "DesignApplication",
  "operatingSystem": "Web",
  "inLanguage": "ko",
  "description": "이름 도장(세로 막도장), 기관 직인, 서명 사인을 브라우저에서 만들어 투명 PNG로 내려받는 무료 도구입니다.",
  "offers": {{ "@type": "Offer", "price": "0", "priceCurrency": "KRW" }},
  "isPartOf": {{ "@type": "WebSite", "name": "뉴미디어교육연구소", "url": "https://www.nmelab.co.kr/" }},
  "provider": {{
    "@type": "EducationalOrganization",
    "name": "뉴미디어교육연구소",
    "url": "https://www.nmelab.co.kr/"
  }}
}}
</script>'''

site_css = r'''
/* ============================================================
   뉴미디어교육연구소 — 도장 만들기 페이지 (stamp.html)
   홈페이지(index.html)와 같은 토큰·서체를 씁니다.
   ============================================================ */
:root{
  --green:#00C471; --green-2:#10B981; --green-3:#059669; --green-ink:#047857;
  --tint:#ECFDF5; --tint-2:#F0FDF7;
  --ink:#18181B; --ink-2:#27272A; --body-c:#3F3F46; --muted:#71717A; --faint:#A1A1AA;
  --line:#E5E7EB; --line-2:#F1F2F4; --soft-2:#F9FAFB;
  --r:12px; --r-lg:16px; --r-xl:20px;
  --sans:"Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","맑은 고딕","Noto Sans KR","Helvetica Neue",Arial,sans-serif;
  --wrap:1180px; --pad:clamp(16px,4vw,28px);
  --sh-xs:0 1px 2px rgba(24,24,27,.05);
  --sh-sm:0 2px 8px -2px rgba(24,24,27,.08),0 1px 2px rgba(24,24,27,.04);
  --sh:0 10px 28px -12px rgba(24,24,27,.18),0 2px 6px -2px rgba(24,24,27,.06);
  --ease:cubic-bezier(.2,.7,.3,1);
}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:#fff;color:var(--body-c);font-family:var(--sans);font-size:15.5px;line-height:1.7;letter-spacing:-.01em;-webkit-font-smoothing:antialiased}
h1,h2,h3,h4,p,figure,ul,ol{margin:0}
ul,ol{margin:0;padding:0;list-style:none}
a{color:inherit;text-decoration:none}
img,svg{max-width:100%;display:block}
button,input,select,textarea{font:inherit;color:inherit}
button{background:none;border:0;cursor:pointer}
:focus-visible{outline:2px solid var(--green);outline-offset:2px;border-radius:6px}
.wrap{width:100%;max-width:var(--wrap);margin:0 auto;padding:0 var(--pad)}
.skip{position:absolute;left:-9999px;top:0;z-index:200;background:var(--ink);color:#fff;padding:.7rem 1.1rem;font-weight:700;border-radius:0 0 10px 0}
.skip:focus{left:0}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:7px;height:44px;padding:0 18px;border-radius:11px;font-size:14px;font-weight:700;letter-spacing:-.02em;border:1px solid transparent;transition:background .2s var(--ease),color .2s var(--ease),border-color .2s var(--ease)}
.btn svg{width:17px;height:17px;flex:none}
.btn--ghost{background:#fff;color:var(--ink-2);border-color:var(--line)}
.btn--ghost:hover{background:var(--soft-2);border-color:#D4D4D8;color:var(--ink)}
.btn--sm{height:38px;padding:0 14px;font-size:13px;border-radius:9px}
/* 헤더 */
.hd{position:sticky;top:0;z-index:70;background:rgba(255,255,255,.96);-webkit-backdrop-filter:saturate(180%) blur(12px);backdrop-filter:saturate(180%) blur(12px);border-bottom:1px solid var(--line-2)}
.hd__in{display:flex;align-items:center;gap:16px;height:66px}
.hd__logo{display:flex;align-items:center;gap:10px;flex:none}
.hd__logo img{width:38px;height:38px;border-radius:10px;flex:none}
.hd__name{font-size:16px;font-weight:800;letter-spacing:-.045em;color:var(--ink);white-space:nowrap}
.hd__en{display:none;font-size:10px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--faint);border-left:1px solid var(--line);padding-left:12px;line-height:1.2}
@media(min-width:1120px){.hd__en{display:block}}
.hd__nav{display:flex;align-items:center;gap:2px;margin-left:auto}
.hd__nav a{display:block;padding:9px 11px;border-radius:9px;font-size:14px;font-weight:600;color:var(--body-c);letter-spacing:-.02em;white-space:nowrap}
.hd__nav a:hover{background:var(--soft-2);color:var(--ink)}
.hd__nav a.is-active{color:var(--green-3);background:var(--tint-2)}
.hd__back{flex:none;margin-left:6px}
@media(max-width:900px){
  .hd__in{height:58px;gap:10px}
  .hd__nav{display:none}
  .hd__name{font-size:15px}
  .hd__logo img{width:34px;height:34px}
  .hd__back{margin-left:auto}
}
/* 페이지 머리 */
.pagehead{padding:clamp(22px,3.4vw,40px) 0 clamp(14px,2vw,22px);background:linear-gradient(180deg,var(--tint-2),#fff 78%);border-bottom:1px solid var(--line-2)}
.kicker{display:inline-flex;align-items:center;gap:7px;font-size:12.5px;font-weight:800;letter-spacing:.02em;color:var(--green-3);margin-bottom:10px}
.kicker::before{content:"";width:16px;height:2px;border-radius:2px;background:var(--green)}
.pagehead h1{font-size:clamp(23px,3.1vw,32px);line-height:1.3;letter-spacing:-.04em;font-weight:800;color:var(--ink)}
.pagehead h1 em{font-style:normal;color:var(--green-3)}
.pagehead p{margin-top:10px;max-width:66ch;font-size:14.6px;color:var(--muted);line-height:1.7;text-wrap:pretty}
.pagehead .badges{display:flex;flex-wrap:wrap;gap:7px;margin-top:14px}
.badge{display:inline-flex;align-items:center;gap:6px;height:26px;padding:0 10px;border-radius:999px;font-size:12px;font-weight:700;background:var(--tint);color:var(--green-ink);border:1px solid #C8F2DE}
.badge--gray{background:var(--soft-2);color:var(--muted);border-color:var(--line)}
/* 도구 배치 */
.tool{padding:clamp(14px,2vw,22px) 0 clamp(26px,4vw,44px)}
.tool .st-app{border:1px solid #e7dece;border-radius:22px;box-shadow:0 18px 44px -30px rgba(60,40,20,.5),0 2px 6px -2px rgba(60,40,20,.08);--st-top:62px}
@media(min-width:901px){.tool .st-app{--st-top:74px}}
/* 이용 안내 */
.guide{padding:0 0 clamp(30px,4.6vw,56px)}
.guide__grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,2vw,18px)}
.card{background:#fff;border:1px solid var(--line);border-radius:var(--r-lg);padding:19px 20px;box-shadow:var(--sh-sm)}
.card h2{font-size:15px;font-weight:800;letter-spacing:-.03em;color:var(--ink);margin-bottom:9px;display:flex;align-items:center;gap:8px}
.card h2 svg{width:17px;height:17px;color:var(--green-3);flex:none}
.card li{font-size:13.4px;line-height:1.72;color:var(--muted)}
.card ol{counter-reset:s;display:grid;gap:7px}
.card ol li{padding-left:22px;position:relative}
.card ol li::before{counter-increment:s;content:counter(s);position:absolute;left:0;top:1px;width:16px;height:16px;border-radius:50%;background:var(--tint);color:var(--green-ink);font-size:10.5px;font-weight:800;display:grid;place-items:center;line-height:1}
.card ul{display:grid;gap:6px}
.card ul li{padding-left:14px;position:relative}
.card ul li::before{content:"";position:absolute;left:0;top:8px;width:5px;height:5px;border-radius:50%;background:var(--green-2)}
@media(max-width:1080px){.guide__grid{grid-template-columns:1fr 1fr}}
@media(max-width:720px){.guide__grid{grid-template-columns:1fr}}
/* 푸터 */
.ft{background:#fff;border-top:1px solid var(--line);padding:clamp(24px,3.4vw,36px) 0 0}
.ft__in{display:flex;flex-wrap:wrap;gap:16px 28px;justify-content:space-between;align-items:flex-start;padding-bottom:18px}
.ft__brand{display:flex;align-items:center;gap:10px}
.ft__brand img{width:34px;height:34px;border-radius:9px}
.ft__brand strong{font-size:15px;font-weight:800;letter-spacing:-.045em;color:var(--ink);display:block}
.ft__brand span{display:block;font-size:9.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--faint)}
.ft__links{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13px;font-weight:600;color:var(--muted)}
.ft__links a:hover{color:var(--green-3)}
.ft__info{width:100%;font-size:12px;line-height:1.8;color:var(--faint)}
.ft__bottom{display:flex;flex-wrap:wrap;gap:8px 18px;justify-content:space-between;align-items:center;padding:14px 0 20px;border-top:1px solid var(--line-2);font-size:12px;color:var(--faint)}
.ft__bottom b{color:var(--muted);font-weight:700}
@media(max-width:560px){body{font-size:15px}.card{padding:16px 17px}}
'''

page_top = f'''<a class="skip" href="#main">본문으로 바로 가기</a>
{header}

<main id="main">
  <section class="pagehead">
    <div class="wrap">
      <span class="kicker">무료 도구 · 도장·직인·사인</span>
      <h1>도장부터 직인, 사인까지<br><em>브라우저에서 바로</em> 만듭니다</h1>
      <p>세로 막도장은 이름 석 자를 꽉 차게, 기관 직인은 이름을 3×3 격자로, 사인은 손가락으로 직접 그리거나 필기체로 씁니다. 테두리·색·투명도·글씨체를 고른 뒤 배경이 투명한 1000×1000 PNG로 내려받아 문서에 바로 붙이세요. 설치도 회원가입도 필요 없습니다.</p>
      <div class="badges">
        <span class="badge">투명 PNG 저장</span>
        <span class="badge">궁서·동해독도·연성 도장체 3종</span>
        <span class="badge badge--gray">고해상도 1000×1000</span>
        <span class="badge badge--gray">상업용 무료 글꼴만 사용</span>
      </div>
    </div>
  </section>

  <section class="tool" aria-label="도장 만들기 도구">
    <div class="wrap">
'''

page_bottom = '''    </div>
  </section>

  <section class="guide" aria-label="이용 안내">
    <div class="wrap">
      <div class="guide__grid">
        <div class="card">
          <h2><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12.4 9.6 17 19 7" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>이렇게 씁니다</h2>
          <ol>
            <li>만들 것을 고릅니다 — 도장·직인·사인.</li>
            <li>글자·테두리·색·글씨체로 다듬습니다.</li>
            <li>PNG로 내려받아 문서에 붙입니다.</li>
          </ol>
        </div>
        <div class="card">
          <h2><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="3" stroke="currentColor" stroke-width="1.7"/><path d="M8.4 12h7.2" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>이럴 때 찾습니다</h2>
          <ul>
            <li>전자결재·내부 문서의 서명란</li>
            <li>강의 자료·수료증·확인서의 직인</li>
            <li>계약서·동의서의 사인</li>
            <li>명함·이력서에 넣는 이름 도장</li>
          </ul>
        </div>
        <div class="card">
          <h2><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 3.6 5 6.4v5.2c0 4.2 3 7.1 7 8.8 4-1.7 7-4.6 7-8.8V6.4L12 3.6Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M9.2 12.1 11.3 14l3.6-3.8" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>알아 두세요</h2>
          <ul>
            <li>법적 효력이 있는 인감은 구청·등기소의 인감 등록을 거쳐야 합니다.</li>
            <li>글꼴은 모두 상업적 이용이 가능한 무료 글꼴입니다. 궁서·동해독도·연성체는 SIL 오픈 폰트 라이선스(OFL)로 배포되어 웹·앱에 자유롭게 넣어 쓸 수 있습니다.</li>
            <li>모든 작업이 브라우저 안에서만 이뤄지고, 입력한 이름은 서버로 보내지 않습니다.</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

</main>

'''

# 페이지 끝: 앱 본문 뒤에 안내·푸터
site_bottom_after_app = page_bottom + footer + '\n'

# 앱 부분(미니앱 파일의 body 안쪽)을 그대로 씁니다.
app_start = app_html.index('<div class="st-app"')
app_end = app_html.index('<div class="st-toast"')
toast_start = app_end
toast_end = app_html.index('</div>', app_html.index('id="stToast"')) + len('</div>')
app_markup = app_html[app_start:toast_end]
# 미니앱에서만 쓰는 시작 스타일 제거
app_markup = app_markup.replace(' id="stApp"', ' id="stApp"')

# 스크립트도 미니앱 파일에서 그대로 가져옵니다.
script_start = app_html.index('<script>\n(function () {')
script_end = app_html.index('</script>', script_start) + len('</script>')
app_script = app_html[script_start:script_end]

site_html = (tmpl
    .replace('{{HTML_ATTR}}', ' lang="ko"')
    .replace('{{HEAD}}', site_head)
    .replace('{{ST_TOP}}', '62px')
    .replace('{{STYLE_EXTRA}}', site_css)
    .replace('{{BODY_CLASS}}', 'st-body st-body--site')
    .replace('{{PAGE_TOP}}', page_top)
    .replace('{{PAGE_BOTTOM}}', site_bottom_after_app)
    .replace('{{DEFAULTS}}', json.dumps({"seal": "홍길동", "jik": "뉴미디어교육연구소", "sign": "홍길동"}, ensure_ascii=False))
    .replace('{{COPY_BTN}}', '''<button type="button" class="st-ghostbtn" id="btnCopy" title="클립보드에 복사">복사</button>'''))

out_app = ROOT / 'mini-apps/stamp-maker/index.html'
out_site = ROOT / 'work_tmp/nmelab-homepage/stamp.html'
out_doc = ROOT / 'documents/뉴미디어교육연구소_도장만들기.html'

app_html = app_html.replace('{{FONTS_CSS}}', fonts_css(include_woff2=False))
site_html = site_html.replace('{{FONTS_CSS}}', fonts_css(include_woff2=True))

# ---------------------------------------------------------------- 글꼴 파일 배포
# 도장·전각 느낌 글꼴 3종(SIL OFL 1.1) 을 미니앱과 홈페이지 폴더의 fonts/ 로 복사합니다.
# 미니앱 폴더는 허용 형식(woff)만 넣습니다 — woff2 는 번들에 들어가지 않습니다.
FONT_SRC = ROOT / 'work_tmp/stamp-src/fonts'
FONT_BASE = ['gungsuh', 'dokdo', 'yeonsung']
APP_FONT_FILES = [f'{n}.woff' for n in FONT_BASE]
SITE_FONT_FILES = [f'{n}.woff2' for n in FONT_BASE] + APP_FONT_FILES
FONT_DOCS = ['OFL.txt', 'README.md']

for dest, names in ((ROOT / 'mini-apps/stamp-maker/fonts', APP_FONT_FILES),
                    (ROOT / 'work_tmp/nmelab-homepage/fonts', SITE_FONT_FILES + FONT_DOCS)):
    dest.mkdir(parents=True, exist_ok=True)
    for name in names:
        src = FONT_SRC / name
        if src.exists():
            (dest / name).write_bytes(src.read_bytes())

# 미니앱 폴더에는 woff 만 남까므로 예전 woff2 파일이 있으면 지웁니다.
for stale in (ROOT / 'mini-apps/stamp-maker/fonts').glob('*.woff2'):
    stale.unlink()
for stale_name in FONT_DOCS:
    p = ROOT / 'mini-apps/stamp-maker/fonts' / stale_name
    if p.exists():
        p.unlink()

out_app.parent.mkdir(parents=True, exist_ok=True)
out_app.write_text(app_html, encoding='utf-8')
out_site.write_text(site_html, encoding='utf-8')

# 파일 하나로 건네는 문서본은 글꼴(woff2)을 안에 품어 상대경로 없이도 그대로 열립니다.
import base64
doc_html = site_html
for n in FONT_BASE:
    b64 = base64.b64encode((FONT_SRC / f'{n}.woff2').read_bytes()).decode('ascii')
    combo = f'url("fonts/{n}.woff2") format("woff2"), url("fonts/{n}.woff") format("woff")'
    doc_html = doc_html.replace(combo, f'url("data:font/woff2;base64,{b64}") format("woff2")')
out_doc.write_text(doc_html, encoding='utf-8')

for p in (out_app, out_site, out_doc):
    print(p, len(p.read_text(encoding='utf-8')), 'chars')
print('logo bytes', len(logo))
for name in SITE_FONT_FILES:
    print('font', name, (FONT_SRC / name).stat().st_size, 'bytes')
