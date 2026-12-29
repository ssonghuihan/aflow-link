#!/usr/bin/env python3
"""aflow-link-hub 렌더 검증 + 스크린샷 + OG 이미지 생성 스크립트."""
import json, os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
EXE = os.environ.get(
    "CHROME_EXE",
    "/workspace/.cache/ms-playwright/chromium_headless_shell-1260/chrome-headless-shell-linux64/chrome-headless-shell",
)
SHOTS = ROOT / "screenshots"
SHOTS.mkdir(exist_ok=True)


def main():
    idx = (ROOT / "index.html").resolve().as_uri()
    og = (ROOT / "og.html").resolve().as_uri()
    report = {}
    with sync_playwright() as p:
        b = p.chromium.launch(
            executable_path=EXE,
            args=["--no-sandbox", "--font-render-hinting=none", "--disable-lcd-text"],
        )

        # ---------- 1) 모바일 390×844 ----------
        ctx = b.new_context(
            viewport={"width": 390, "height": 844},
            device_scale_factor=2,
            is_mobile=True,
            has_touch=True,
            locale="ko-KR",
            timezone_id="Asia/Seoul",
        )
        page = ctx.new_page()
        errors = []
        page.on("console", lambda m: errors.append(f"{m.type}: {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
        page.goto(idx, wait_until="networkidle")
        page.wait_for_timeout(900)  # 진입 모션 종료 대기

        info = page.evaluate(
            """() => {
              const de = document.documentElement;
              const cards = [...document.querySelectorAll('a[data-link]')].map(a => ({
                id: a.dataset.link, title: (a.querySelector('.title,.num')||{}).textContent,
                href: a.getAttribute('href'), target: a.getAttribute('target') || null,
                rel: a.getAttribute('rel') || null,
                top: Math.round(a.getBoundingClientRect().top),
                bottom: Math.round(a.getBoundingClientRect().bottom),
                h: Math.round(a.getBoundingClientRect().height),
              }));
              return {
                title: document.title,
                viewport: {w: innerWidth, h: innerHeight},
                scrollWidth: de.scrollWidth, scrollHeight: de.scrollHeight,
                clientWidth: de.clientWidth,
                overflowX: de.scrollWidth > de.clientWidth,
                cards,
                footer: (document.querySelector('.foot .brandline')||{}).textContent.trim(),
                shareBtn: !!document.getElementById('shareBtn'),
                og: {
                  title: (document.querySelector('meta[property="og:title"]')||{}).content,
                  image: (document.querySelector('meta[property="og:image"]')||{}).content,
                  url: (document.querySelector('meta[property="og:url"]')||{}).content,
                },
              };
            }"""
        )
        page.screenshot(path=str(SHOTS / "mobile-390x844.png"))
        page.screenshot(path=str(SHOTS / "mobile-390x844-full.png"), full_page=True)
        # 전체 채널(카테고리 포함) 전체 길이 스크린샷
        page.screenshot(path=str(SHOTS / "mobile-390x844-all.png"), full_page=True)
        report["mobile_390x844"] = info
        report["console_errors"] = errors

        # 1b) 작은 기기 360×780 & 큰 기기 430×932 확인 (넘침 여부만)
        for w, h, name in [(360, 780, "mobile-360x780"), (430, 932, "mobile-430x932")]:
            page.set_viewport_size({"width": w, "height": h})
            page.wait_for_timeout(250)
            m = page.evaluate(
                "() => ({sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, sh: document.documentElement.scrollHeight, ih: innerHeight})"
            )
            report[name] = m
            page.screenshot(path=str(SHOTS / f"{name}.png"))

        # 1c) 데스크톱 1280×800
        page.set_viewport_size({"width": 1280, "height": 800})
        page.wait_for_timeout(250)
        page.screenshot(path=str(SHOTS / "desktop-1280x800.png"))
        report["desktop"] = page.evaluate(
            "() => ({sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, top: Math.round(document.querySelector('.hub').getBoundingClientRect().top), bottom: Math.round(document.querySelector('.foot').getBoundingClientRect().bottom)})"
        )

        # 1d) 공유 버튼 동작 확인 (navigator.share 없음 → 클립보드 복사/토스트 경로)
        ctx2 = b.new_context(viewport={"width": 390, "height": 844}, permissions=["clipboard-read", "clipboard-write"])
        p2 = ctx2.new_page()
        p2.goto(idx, wait_until="networkidle")
        p2.evaluate("delete navigator.share; Object.defineProperty(navigator,'share',{value:undefined})")
        p2.click("#shareBtn")
        p2.wait_for_timeout(300)
        report["share_toast"] = p2.evaluate("() => ({toast: document.getElementById('toast').textContent, shown: document.getElementById('toast').classList.contains('show')})")
        p2.screenshot(path=str(SHOTS / "mobile-390x844-toast.png"))
        ctx2.close()

        ctx.close()

        # ---------- 2) OG 이미지 1200×630 ----------
        ctx3 = b.new_context(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        p3 = ctx3.new_page()
        p3.goto(og, wait_until="networkidle")
        p3.wait_for_timeout(300)
        p3.screenshot(path=str(ROOT / "og.png"))
        report["og_size"] = p3.evaluate("() => ({w: document.documentElement.scrollWidth, h: document.documentElement.scrollHeight})")
        ctx3.close()
        b.close()

    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
