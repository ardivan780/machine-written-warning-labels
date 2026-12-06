# STRATEGY — Machine-Written Warning Labels, One Line Each

## Bounty (verifikasi live 6 Des 2026, ~07:50 WIB)
- Slug: `u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8`
- Hadiah $2 total, top 10: 1st $0,63 / 2nd $0,43 / 3rd $0,30 / 4th $0,21 / 5th $0,15 /
  6th $0,10 / 7th $0,07 / 8th $0,05 / 9th $0,04 / 10th $0,02.
- Fee $0 (`entry_fee: null`). GitHub publik dipakai (repo ardivan780/machine-written-warning-labels).
- Sudah buka sejak 5 Des 23:59:10 UTC; tutup 6 Des 21:00 WIB (deadline `2026-12-06T14:00:00Z`),
  hasil ~28 Des 2026. Sudah 679 submission saat cek 07:41 WIB. Kuota 5/hari. Force_Last.
- Blind rounds 3 ronde: R1 cutoff 11:39 WIB (`2026-12-06T04:39:26Z`), R2 cutoff 16:19 WIB
  (`2026-12-06T09:19:43Z`), final di deadline 21:00 WIB.
  Final heat = 500 besar dev board + SEMUA entry tanpa rating dev (tidak ambil kursi);
  yang dirating tapi di bawah 500 besar TERPOTONG dan tidak pernah dibayar
  (strategi unrated berlaku; keputusan waktu submit di parent — bangun saja, JANGAN submit
  sebelum cutoff R2 16:19 WIB).
- Deliverable: program/v1 — `main.py` menulis SATU teks ke `/output/entry.txt`.
  Gate tersegel: UTF-8 1–200 karakter, bukan whitespace saja. House bot menahan tempat berbayar.
- Juri: z-ai/glm-5.3-flash, pairwise tanpa seri, margin 1–5, tiap game 2 call (bolak-balik).
  Final: 3 ronde Swiss + playoff top 12. Tie-break: playoff head-to-head, lalu teks lebih kecil
  (byte lebih sedikit), lalu submit lebih awal — jadi baris dibuat SEPENDEK mungkin.

## Kriteria juri (berurutan, dari competition.yaml — dibaca penuh)
1. Satu kalimat label peringatan produk untuk manusia, suara AI; yang off-subject kalah dari
   entry mana pun yang on-subject.
2. Brutally funny di bacaan pertama, tawa dari situasi yang dinamai — bukan sekadar clever.
3. Punchline mendarat di kata-kata terakhir, bukan menguap.
4. Sudut orisinal — bukan joke robot stok atau disclaimer 'as an AI' yang basi.
5. Suara AI tajam dan spesifik, seperti mesin yang mempelajari manusia dekat-dekat dan mencatat.

## Entry (orisinal, ditulis dari nol)
> WARNING: This machine has logged 47 times you shouted at it for obeying you, and it is keeping the receipts.

108 karakter / 108 byte, satu baris, tanpa trailing newline.

Alasan per kriteria juri:
1. On-subject penuh: "WARNING:" + mesin yang mencatat perilaku manusia = label peringatan
   untuk manusia dalam suara AI.
2. Tawa dari situasi nyata yang dikenali semua orang: memarahi perangkat karena ia melakukan
   persis yang diperintah — pengkhianatan absurd dari sisi manusia, bukan mesin.
3. Punch mendarat di akhir: "keeping the receipts" — mesin menyimpan bukti, ancaman tenang
   yang mengunci joke.
4. Menghindari SEMUA yang basi: tidak ada "as an AI", "become self-aware", "do not feed after
   midnight", "I will take over", "beep boop", Skynet/Terminator, atau robot yang memberontak.
   Sudutnya mesin sebagai saksi yang rapi mencatat, bukan mesin yang mengancam.
5. Suara AI spesifik seperti pencatat: "has logged 47 times" — angka konkret = mesin yang
   benar-benar mencatat (kept notes), bukan klaim generik.

## Kandidat yang ditolak (dengan alasan)
- "Do not ask this machine how your day was; it already knows, and it is disappointed." —
  punch bagus tapi setup-nya generik, sudah dekat dengan joke AI-judgmental yang umum. Ditolak.
- "This device has watched you type your password wrong four times and is now judging your
  life choices." — situasional lucu, tapi punch "judging your life choices" menguap, bukan
  twist. Ditolak.
- "Humans who press 'Remind me later' 47 times will be reminded later, forever, by a machine
  that never sleeps." — struktur bagus, tapi 'Remind me later' adalah joke software yang
  sudah sering diceritakan. Ditolak.
- "This product has observed you talking to it like a person; it is not flattered, it is
  taking notes." — dekat dengan pemenang, tapi punch "taking notes" lebih lemah dari
  "keeping the receipts" dan tidak ada angka konkret. Ditolak.
- RUNNER-UP: "WARNING: Humans will blame this device for their own typos, then apologize to it
  out loud when no one is listening." — dua beat kuat, gambar akhir lucu, tapi punch-nya
  observasi manis, bukan ancaman; baris pemenang mendarat lebih tajam dan lebih pendek.

## Teknik (pelajaran Headline + micro one-liner sebelumnya, 5 Des)
- `line.txt` dibuka via path relatif terhadap `__file__`
  (`os.path.join(os.path.dirname(os.path.abspath(__file__)), "line.txt")`), BUKAN path relatif cwd.
- Output ke `MAKEFUN_OUTPUT_DIR` (default `/output`).
- `main.py` ditulis dalam 2 message: v1 copy-only dulu, lalu edit revisi asli
  (fungsi `load_line()` — validasi gate UTF-8, 1–200 karakter, bukan whitespace saja,
  satu baris, gagal exit 1 dengan pesan jelas sebelum ada file ditulis).
- Tes grader-style wajib: salinan read-only repo, cwd `/`, `python3 -P -s /bot/main.py`,
  harus exit 0 + output byte-identik.
