# 에이플로우(AFLOW) 공식 링크 허브

인스타그램·틱톡·유튜브 프로필에 걸 수 있는 **0원 자체 프로필 링크 페이지**입니다.
외부 서비스(Linktree 등)·외부 CDN·외부 폰트 없이 `index.html` 파일 하나로 동작합니다.

## 파일

| 파일 | 설명 |
|---|---|
| `index.html` | 링크 허브 본체 (단일 HTML, 인라인 CSS·JS·SVG) |
| `og.png` | 공유 카드 이미지 1200×630 (OG/Twitter) |
| `og.html` | `og.png` 원본 소스 (1200×630 렌더용) |
| `tools/shoot.py` | 모바일/데스크톱 스크린샷·검증·OG 이미지 재생성 스크립트 |
| `screenshots/` | 렌더 검증 스크린샷 (`mobile-390x844.png` 등) |
| `deploy.sh` | GitHub Pages 배포 스크립트 (GitHub 연결이 살아 있을 때만 동작) |

## 연결된 링크 (검증 완료)

| 구분 | 이름 | URL |
|---|---|---|
| 강조 | 📺 오늘의 온기 (유튜브 쇼츠) | https://www.youtube.com/@warmthtoday |
| 강조 | 🏢 애드 온 스튜디오 (아파트 광고 견적 · AI 광고영상) | https://ssonghuihan.github.io/adon-studio/ |
| 보조 | 📝 머니로그 (티스토리) | https://lhous.tistory.com |
| 보조 | 📢 애드 온 (티스토리) | https://lhousad.tistory.com |
| 문의 | 📞 전화 문의 | tel:1551-0541 (에이플로우 대표번호 1551-0541) |

푸터: `에이플로우(AFLOW) · 1551-0541`

## 링크 추가·수정 방법 (한 줄만 추가)

`index.html` 아래쪽 `<script>` 안의 `HUB.links` 배열에 객체 **한 줄**을 추가하면 화면이 자동으로 그려집니다.

```js
{ id:'instagram', slot:'list', accent:'neutral', icon:'arrow', kicker:'인스타그램', title:'@계정명', desc:'한 줄 소개', href:'https://www.instagram.com/계정명' },
```

- `slot`: `'featured'`(상단 강조 카드) 또는 `'list'`(보조 카드)
- `accent`: `'warm'`(주황) · `'blue'`(파랑) · `'neutral'`(회색) — `featured`에서만 색이 적용됩니다
- `icon`: `youtube` `building` `pen` `megaphone` `phone` `arrow`
- 전화번호 변경: 같은 배열 아래 `HUB.call.number` / `href`, 푸터는 `HUB.footer`
- 배포 주소가 바뀌면: `HUB.siteUrl` + `<head>`의 `canonical` · `og:url` · `og:image` · `twitter:image`

## 로컬 미리보기

```bash
cd work/aflow-link-hub
python3 -m http.server 8000
# → http://localhost:8000/
```

## GitHub Pages 배포 (`https://ssonghuihan.github.io/aflow-link/`)

> 기존 `ssonghuihan/adon-studio` 리포지토리는 절대 건드리지 않습니다. 새 리포지토리 `aflow-link`만 만듭니다.

GitHub 연결이 살아 있는 상태에서:

```bash
bash work/aflow-link-hub/deploy.sh
```

스크립트가 하는 일:
1. `gh auth status` / `gh api user` 로 인증 확인 (없으면 즉시 중단)
2. `ssonghuihan/aflow-link` 리포지토리 생성(없을 때만) 후 `main` 브랜치 push
3. GitHub Pages 활성화(`main` / `/`) → 몇 분 뒤 `https://ssonghuihan.github.io/aflow-link/` 공개

배포 뒤 확인:
- `https://ssonghuihan.github.io/aflow-link/` 이 200 인지
- `https://ssonghuihan.github.io/aflow-link/og.png` 이 200 인지

## 스크린샷·OG 재생성

```bash
LD_LIBRARY_PATH=/workspace/tmp/pw/sysroot/usr/lib/x86_64-linux-gnu:/workspace/tmp/pw/sysroot/usr/lib/x86_64-linux-gnu/nss \
  python3 work/aflow-link-hub/tools/shoot.py
```

(Playwright 헤드리스 Chromium 이 `/workspace/.cache/ms-playwright/chromium_headless_shell-1260/` 에 설치돼 있고, 부족한 시스템 라이브러리는 `/workspace/tmp/pw/sysroot` 에 풀어 둔 상태 기준입니다.)
