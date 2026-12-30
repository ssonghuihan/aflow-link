#!/usr/bin/env bash
# 에이플로우(AFLOW) 링크 허브 → GitHub Pages 배포
#   대상: https://ssonghuihan.github.io/aflow-link/  (새 리포지토리 aflow-link)
#   ⚠️ 기존 ssonghuihan/adon-studio 는 절대 건드리지 않습니다.
set -euo pipefail

OWNER="ssonghuihan"
REPO="aflow-link"
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

if [ "$REPO" = "adon-studio" ]; then
  echo "[중단] adon-studio 는 배포 대상이 아닙니다." >&2
  exit 1
fi

# 1) GitHub 인증 확인 (Pickle GitHub 연결 또는 gh auth login)
if ! command -v gh >/dev/null 2>&1; then
  echo "[중단] gh CLI 가 없습니다." >&2
  exit 1
fi
if ! gh api user --jq .login >/dev/null 2>&1; then
  echo "[중단] GitHub 연결이 없습니다. Pickle 앱에서 GitHub 를 연결하거나 gh auth login 후 다시 실행하세요." >&2
  exit 1
fi
echo "[1/4] GitHub 인증 확인 완료: $(gh api user --jq .login)"

# 2) git 저장소 준비
if [ ! -d .git ]; then
  git init -b main >/dev/null
fi
if ! git remote get-url origin >/dev/null 2>&1; then
  git remote add origin "https://github.com/$OWNER/$REPO.git"
fi
git add -A
if ! git diff --cached --quiet; then
  git -c user.name="$OWNER" -c user.email="$OWNER@users.noreply.github.com" commit -m "에이플로우 링크 허브 배포" >/dev/null
fi

# 3) 리포지토리 생성(없을 때만) + push
if ! gh repo view "$OWNER/$REPO" >/dev/null 2>&1; then
  echo "[2/4] 새 리포지토리 생성: $OWNER/$REPO (public)"
  if ! gh repo create "$OWNER/$REPO" --public --description "에이플로우(AFLOW) 공식 링크 허브" --source=. --remote=origin --push; then
    echo "[중단] GitHub 연결 토큰으로 새 리포지토리를 만들 수 없습니다." >&2
    echo "  → 브라우저에서 https://github.com/new 를 열어 이름 '$REPO' · Public · README 없이 생성한 뒤," >&2
    echo "     Pickle GitHub 연결이 그 리포지토리에 접근할 수 있게 한 다음 이 스크립트를 다시 실행하세요." >&2
    exit 1
  fi
else
  echo "[2/4] 기존 리포지토리 사용: $OWNER/$REPO"
  git push -u origin main
fi

# 4) GitHub Pages 활성화 (main / root) — 이미 켜져 있으면 그대로 둠
if gh api "repos/$OWNER/$REPO/pages" >/dev/null 2>&1; then
  echo "[3/4] GitHub Pages 이미 활성화됨"
else
  echo "[3/4] GitHub Pages 활성화 요청 (main / /)"
  gh api -X POST "repos/$OWNER/$REPO/pages" \
    -f "source[branch]=main" -f "source[path]=/" >/dev/null 2>&1 || true
  if gh api "repos/$OWNER/$REPO/pages" >/dev/null 2>&1; then
    echo "  GitHub Pages 활성화 완료"
  else
    echo "  [안내] Pickle GitHub 앱 토큰에는 Pages 권한이 없어 API로 켜지 못했습니다(403)." >&2
    echo "  → 브라우저에서 https://github.com/$OWNER/$REPO/settings/pages 를 열어" >&2
    echo "     Build and deployment → Source: 'Deploy from a branch' → Branch: main · / (root) → Save" >&2
  fi
fi

echo "[4/4] 완료. 1~3분 뒤 확인:"
echo "  https://$OWNER.github.io/$REPO/"
echo "  https://$OWNER.github.io/$REPO/og.png"
