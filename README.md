# 도장 만들기 · 직인·사인 만들기 — 뉴미디어교육연구소

이름 도장(세로 막도장), 기관·단체 직인, 서명 사인을 브라우저에서 바로 만들어 **배경이 투명한 1000×1000 PNG**로 내려받는 무료 도구입니다. 설치도 회원가입도 필요 없습니다.

- 공유용 웹페이지: <https://gweonmiyong-oss.github.io/stamp/>
- 홈페이지 안내 페이지: <https://www.nmelab.co.kr/stamp.html>
- 피클(Pickle) 미니앱 `도장 만들기`의 실행 소스도 이 저장소에 있습니다.

> 만든 도장은 문서에 붙이는 이미지입니다. 법적 효력이 있는 인감은 구청·등기소의 인감 등록을 거쳐야 합니다.

## 폴더 구성

| 경로 | 내용 |
|---|---|
| `index.html` | 공유용 독립 웹페이지 한 파일. GitHub Pages(`https://gweonmiyong-oss.github.io/stamp/`)로 바로 게시됩니다. |
| `fonts/` | 위 웹페이지가 쓰는 글꼴(`.woff2`·`.woff`)과 라이선스(`OFL.txt`, `README.md`). |
| `mini-app/index.html` | 피클 미니앱 실행 소스 한 파일. 기본 예시 이름은 `홍길동`, 직인 예시는 `뉴미디어교육연구소`입니다. |
| `mini-app/fonts/` | 미니앱에 번들된 글꼴 3종(`gungsuh.woff`, `dokdo.woff`, `yeonsung.woff`). |
| `src/app.html` | 미니앱과 홈페이지가 함께 쓰는 공용 앱 템플릿(HTML·CSS·JS 원본). |
| `src/build.py` | `app.html`에 글꼴·머리말을 넣어 미니앱(`mini-app/index.html`)과 홈페이지용 `stamp.html`을 만드는 빌드 스크립트. |
| `src/make_standalone.py` | 홈페이지용 `stamp.html`에서 공유용 독립 웹페이지 `index.html`을 만드는 스크립트. |

### 실행 방법

- **공유용 웹페이지**: `https://gweonmiyong-oss.github.io/stamp/` 를 여는 것만으로 실행됩니다. `index.html`과 `fonts/`를 같은 폴더 구조로 두면 로컬에서도 열 수 있습니다.
- **피클 미니앱**: `mini-app/index.html`이 진입 파일입니다. 피클 미니앱은 `.woff`만 불러오므로 `mini-app/fonts/`의 `.woff` 3종을 함께 두어야 글꼴이 표시됩니다. 피클 앱에서는 `mini-app/index.html`을 미니앱 소스로 지정합니다(`pickle://mini-app?id=f63b0bf0-c567-4ad2-a8a1-9ecf42a26056`).
- **빌드**: `src/build.py`는 `src/app.html`을 읽어 앱 HTML을 만들고, `src/make_standalone.py`는 그 결과에서 독립 웹페이지를 만듭니다. 두 스크립트의 `ROOT` 경로는 제작 당시 작업 폴더(`/workspace/work_tmp/...`) 기준이므로 다른 곳에서 빌드할 때는 경로를 맞춰 주세요. `build.py`는 홈페이지 머리말·푸터·파비콘을 `stamp.html`에서 가져오며, 기본 예시 이름(`DEFAULTS`)도 이 스크립트에서 정합니다.

## 도장 앱 기능

- **이름 도장**: 이름 석 자를 꽉 차게 넣는 세로 막도장
- **직인**: 기관·단체 이름을 3×3 격자로 배열
- **사인**: 손가락으로 직접 그리거나 필기체로 작성
- 테두리(원형·사각형·타원)와 두께, 색, 투명도, 글씨체 선택
- 글꼴 3종 번들(궁서·동해독도·연성체) + 인기 무료 글꼴 불러오기, 내 폰트 직접 등록
- 1000×1000 투명 PNG 저장

## 무료 글꼴 라이선스

도장·전각 느낌 글꼴 3종은 모두 **SIL 오픈 폰트 라이선스 1.1(OFL)** 로 배포되어 상업적 이용, 웹·앱 임베딩, 수정·재배포가 허용됩니다. 라이선스 전문은 `fonts/OFL.txt`에 있습니다.

| 글꼴 | 파일 | 저작권 |
|---|---|---|
| 궁서 (Gungsuh) | `gungsuh.woff` / `gungsuh.woff2` | Copyright 2024 The Batang and Gungsuh Project Authors |
| 동해 독도체 (East Sea Dokdo) | `dokdo.woff` / `dokdo.woff2` | Copyright (c) YoonDesign Inc. All Rights Reserved. |
| 연성체 (Yeon Sung) | `yeonsung.woff` / `yeonsung.woff2` | Copyright 2018 The BM YEONSUNG Project Authors |

원본 배포처: <https://github.com/google/fonts> 의 `ofl/gungsuh`, `ofl/eastseadokdo`, `ofl/yeonsung`. 글꼴 파일만 따로 떼어 파는 것은 라이선스에서 금지되어 있습니다.
