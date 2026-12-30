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
| `tools/check_urls.sh` + `tools/urls.tsv` | 채널 URL HTTP 상태·제목 일괄 점검 스크립트 |
| `screenshots/` | 렌더 검증 스크린샷 (`mobile-390x844-all.png` = 전체 채널 길이 캡처) |
| `deploy.sh` | GitHub Pages 배포 스크립트 |

## 연결된 링크 (2026-12-30 실검증 — 실제 열리는 운영 채널만)

### 상단 대표 카드 (featured)
| 이름 | URL |
|---|---|
| 📺 오늘의 온기 (유튜브 쇼츠) | https://www.youtube.com/@warmthtoday |
| 🏢 애드 온 스튜디오 (아파트 광고 견적 · AI 광고영상) | https://ssonghuihan.github.io/adon-studio/ |

### 🎬 유튜브 (4)
| 이름 | URL |
|---|---|
| Seoul Jazz Dabang | https://www.youtube.com/@seouljazzdabang |
| 역사 한 스푼 · hanspoonhistory | https://www.youtube.com/@hanspoonhistory |
| 역사 한 스푼 · historyonespoon | https://www.youtube.com/@historyonespoon |
| SSONGHUI STUDIO | https://www.youtube.com/@ssonghui_studio |

### 📝 블로그 (4)
| 이름 | URL |
|---|---|
| 역사 한 스푼 (네이버 블로그) | https://blog.naver.com/sssonghui |
| 머니로그 (티스토리) | https://lhous.tistory.com |
| 애드 온 (티스토리) | https://lhousad.tistory.com |
| 오인가족 이야기 (티스토리) | https://05in.tistory.com |

### 🏢 사업 · 쇼핑몰 (3)
| 이름 | URL |
|---|---|
| 플로우픽 (카페24) | https://ssonghui001.cafe24.com |
| 애드 온 스튜디오 (카페24) | https://ssonghui001.cafe24.com/shop2/ |
| 애드 온 스튜디오 (대체 주소 · Cloudflare Pages) | https://adon-studio.pages.dev |

### 📱 SNS (6)
| 이름 | URL |
|---|---|
| 인스타그램 @theplusw | https://www.instagram.com/theplusw/ |
| 인스타그램 @must_song | https://www.instagram.com/must_song/ |
| 스레드 @theplusw | https://www.threads.net/@theplusw |
| X @ssonghui_assets | https://x.com/ssonghui_assets |
| 핀터레스트 @ssonghui_assets | https://www.pinterest.com/ssonghui_assets/ |
| 틱톡 @ssonghui.studio | https://www.tiktok.com/@ssonghui.studio |

### 🛍️ 디지털 스토어 (4)
| 이름 | URL |
|---|---|
| BOOTH | https://ssonghui.booth.pm |
| Gumroad | https://ssonghui.gumroad.com |
| itch.io | https://ssonghui.itch.io |
| Whop | https://whop.com/ssonghui-studio |

### 📞 연락처
전화 문의 `tel:1551-0541` (에이플로우 대표번호 1551-0541) · 푸터 `에이플로우(AFLOW) · 1551-0541`

### 제외한 채널 (작업노트 `채널` 탭 24행 중 — 확인 결과 미개설·일시정지)
| 채널 | 제외 이유 (2026-12-30 확인) |
|---|---|
| 인스타그램 @lhouslife | embed 페이지가 비존재 핸들 대조군과 동일한 빈 셸 — 계정 없음/일시정지 |
| Pinkoi store/ssonghui | HTTP 403 + 브라우저 Cloudflare 사람 확인 미통과, 시트 상태 "입점 심사 중" |
| Etsy shop/SsonghuiStudio | 샵은 열리지만 "No items listed at this time" · 0 sales — 상품 0개 개설 대기 |

## 링크 추가·수정 방법 (한 줄만 추가)

`index.html` 아래쪽 `<script>` 안의 `HUB` 객체를 고칩니다.

- 상단 대표 카드: `HUB.featured` 배열에 객체 한 줄
- 카테고리 채널: `HUB.groups` 안 해당 카테고리의 `links` 배열에 한 줄

```js
{ id:'instagram', icon:'instagram', title:'인스타그램 @계정명', desc:'한 줄 소개', href:'https://www.instagram.com/계정명' },
```

- `icon`: `youtube` `building` `pen` `megaphone` `phone` `arrow` `globe` `instagram` `threads` `x` `pinterest` `tiktok` `store`
- `accent`: `'warm'`(주황) · `'blue'`(파랑) — `featured` 에서만 적용
- 전화번호 변경: `HUB.call.number` / `href`, 푸터는 `HUB.footer`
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
1. `gh api user` 로 인증 확인 (없으면 즉시 중단)
2. `ssonghuihan/aflow-link` 리포지토리 생성(없을 때만) 후 `main` 브랜치 push
3. GitHub Pages 활성화(`main` / `/`) → 몇 분 뒤 `https://ssonghuihan.github.io/aflow-link/` 공개

> ⚠️ **2026-12-30 확인된 제약**: Pickle GitHub 연결 토큰은 GitHub App 설치 토큰이라
> `POST /user/repos`·GraphQL `createRepository`(저장소 생성)와 `POST /repos/.../pages`(Pages 활성화)가
> `403 Resource not accessible by integration`으로 막힙니다. `workflows` 파일 푸시도 거부됩니다.
> → 저장소 `aflow-link`를 송희 님이 https://github.com/new 에서 1회 만들고, Pages는 저장소
> Settings → Pages → Source: Deploy from a branch → `main` / `/ (root)` → Save 로 1회 켜 주시면 해결됩니다.
> **2026-12-30 09:04 KST 배포 완료** — `https://ssonghuihan.github.io/aflow-link/` (Pages `built`, main `285a812`).
> 이후 콘텐츠 수정은 `git push`만 하면 자동 재빌드됩니다.

배포 뒤 확인:
- `https://ssonghuihan.github.io/aflow-link/` 이 200 인지
- `https://ssonghuihan.github.io/aflow-link/og.png` 이 200 인지

## URL 점검

```bash
bash work/aflow-link-hub/tools/check_urls.sh < work/aflow-link-hub/tools/urls.tsv
```

## 스크린샷·OG 재생성

```bash
LD_LIBRARY_PATH=/workspace/tmp/pw/sysroot/usr/lib/x86_64-linux-gnu:/workspace/tmp/pw/sysroot/usr/lib/x86_64-linux-gnu/nss \
  python3 work/aflow-link-hub/tools/shoot.py
```

(Playwright 헤드리스 Chromium 이 `/workspace/.cache/ms-playwright/chromium_headless_shell-1260/` 에 설치돼 있고, 부족한 시스템 라이브러리는 `/workspace/tmp/pw/sysroot` 에 풀어 둔 상태 기준입니다.)
