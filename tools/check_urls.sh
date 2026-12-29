#!/usr/bin/env bash
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
TMPBODY="$(mktemp)"
while IFS=$'\t' read -r name url; do
  [ -z "$url" ] && continue
  out=$(curl -sS -L --max-time 25 -A "$UA" -H "Accept-Language: ko-KR,ko;q=0.9,en;q=0.8" -o "$TMPBODY" -w "%{http_code}\t%{url_effective}\t%{size_download}" "$url" 2>&1 || echo "ERR")
  code=$(printf '%s' "$out" | cut -f1)
  eff=$(printf '%s' "$out" | cut -f2)
  size=$(printf '%s' "$out" | cut -f3)
  title=$(python3 -c "
import re,sys
try:
    s=open(sys.argv[1],'rb').read(300000).decode('utf-8','ignore')
    m=re.search(r'<title[^>]*>(.*?)</title>', s, re.S|re.I)
    t=re.sub(r'\s+',' ',m.group(1)).strip() if m else ''
    print(t[:140])
except Exception:
    print('')
" "$TMPBODY")
  printf '%s | %s | HTTP %s | size %s | eff %s | title: %s\n' "$name" "$url" "$code" "$size" "$eff" "$title"
done
rm -f "$TMPBODY"
