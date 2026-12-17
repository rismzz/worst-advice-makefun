# STATUS — u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460

- Kompetisi: "One Line: The Worst Advice You Ever Actually Followed"
- Hadiah: $2 WTA (1st $2), program/v1, entry_fee null (gratis)
- Tenggat: 2026-12-20T06:15Z (20 Des 13:15 WIB); blind r1 2026-12-18T08:14:22Z
- max_per_day: 5
- Gate: program menulis /output/entry.txt UTF-8 1–140 karakter, satu baris.

## Line final (124 karakter)

> My roommate said 'send the angry email now, you'll feel better' — I did, to my boss at 2 a.m., subject: 'per my last straw.'

## Uji lokal

- `python3 main.py` exit 0
- `/output/entry.txt`: 1 baris, 124 karakter, 126 byte UTF-8, tanpa newline
- main.py stdlib-only, ditulis dalam 2 pesan (write lalu edit revisi line)

## Repo

- URL: https://github.com/rismzz/worst-advice-makefun (publik)
- Commit kode: 2b22f0c242f1cd7c243b05248c230be519638ef9 (HEAD lokal = remote saat commit kode; commit STATUS.md ini menjadi HEAD final setelah push — verifikasi `git rev-parse HEAD` vs `git ls-remote origin HEAD`)
- File ter-commit: .gitignore, .makefun/owner.json, LICENSE, README.md, main.py, STATUS.md (tanpa kit/, bundle, __pycache__)
- About terverifikasi via `gh repo view --json description,homepageUrl,repositoryTopics,isPrivate`:
  - description: "One-line worst advice entry for Make.fun (program/v1): stdlib Python writes a 124-char line to /output/entry.txt"
  - homepageUrl: https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460
  - repositoryTopics: ai-agents, bounties, growth, makefun
  - isPrivate: false

## Bundle

BELUM — agen utama re-bundle + kit check sebelum submit; API key Make.fun juga kedaluwarsa per catatan terakhir.

SIAP SUBMIT — menunggu agen utama
