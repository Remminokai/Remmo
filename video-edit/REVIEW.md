# Sump Akuarium — Part 1 · Nota edit (PREVIEW, belum final)

**Format:** 1080×1920 (9:16), 30 fps, **29.0 s**. Untuk Reels / TikTok / Shorts.
**Sumber:** `IMG_3031.MOV` (65 s, pasang stand) + `IMG_3032.MOV` (214 s, masuk sump tank).

## Transcript

Dah transcribe kedua-dua klip guna Whisper large-v3 (Bahasa Melayu). **Tiada dialog langsung.**
Whisper cuma keluarkan ayat "halusinasi" biasa atas bunyi senyap ("Terima kasih kerana menonton",
"Jangan lupa berlangganan"), dan bacaan loudness sahkan tiada suara bercakap. Jadi:

- tiada caption, sebab tak ada apa yang dicakap;
- cerita dibawa oleh **teks atas skrin + SFX + speed ramp**.

Transcript mentah ada dalam `transcripts/`.

## Senarai cut (EDL)

| Masa film | Shot | Sumber | Kelajuan | Apa yang dibuang |
|---|---|---|---|---|
| 0.00–2.40 | **HOOK**: hasil akhir dulu + "SUDUT KOSONG / JADI MACAM NI" | B 209.4–210.5 | 0.45× | — |
| 2.40–3.90 | SEBELUM: sudut kosong | A 3.0–4.5 | 1× | **19 s sudut kosong / dead air** (A 0–19) |
| 3.90–6.90 | 01 Pasang stand | A 19–28 | 3× | — |
| 6.90–10.40 | 01 Level & laras | A 29–57 | 8× | adjust stand berulang-ulang |
| 10.40–12.20 | ✓ STAND SIAP | A 62–64.7 | 1.5× | A 57–62 (pusing-pusing) |
| 12.20–16.20 | 02 Masuk sump tank | B 13–29 | 4× | B 0–13 (berdiri, tunduk, keluar masuk frame) |
| 16.20–20.20 | 03 Lap & kemaskan | B 40–80 | 10× | B 29–40 |
| 20.20–24.20 | 03 (jump cut) | B 160–200 | 10× | **B 80–160: 80 s lap kaca berulang** |
| 24.20–29.00 | REVEAL: "SUMP SIAP." + "FOLLOW UNTUK PART 2" | B 209.4–210.5 | 0.22× | B 200–209 dan B 210.5+ (tangan masuk frame, kamera pan) |

Daripada **4 min 39 s** footage mentah jadi **29 s**.

## Motion graphics

- Hook guna punch-in pada tangki (1.32× → 1.08×). Pada frame 0 headline dah ada atas skrin, jadi boleh terus jadi thumbnail.
- Ada whip pan masa masuk SEBELUM dan STEP 2, dan white flash dip masa masuk STEP 1 dan masa REVEAL.
- Kad step 01 / 02 / 03 pada plate putih, dengan chip kelajuan (3× → 8×, 4×, 10×).
- Progress bar 4 titik di atas kad, ikut perjalanan build dari step 1 sampai siap.
- Masa stand siap keluar badge "STAND SIAP" dengan tick yang dilukis.
- Punch-in pada step 3 dan pada jump cut, kemudian punch-out besar masa reveal.

## SFX (bundled, lesen Pixabay)

- `impact-bass` pada hook dan pada reveal.
- `whoosh` dan `whoosh-cinematic` bergilir pada setiap whip atau transition.
- `click-soft` setiap kali chip kelajuan muncul atau bertukar.
- `pop` pada badge STAND SIAP dan pada CTA.
- `riser` selama 3.4 s naik ke reveal, ditambah `sparkle` masa reveal.

Setiap SFX diletak supaya peak bunyi jatuh 1 frame selepas visual. Level dah diukur dengan alat
(`hyperframes audio`), tapi **belum didengar** oleh telinga manusia.

## Perlu tindakan abang

1. **Muzik: belum ada.** Tak ada track muzik dalam folder, dan saya tak boleh guna katalog muzik
   HeyGen tanpa akaun. Cadangan: tambah trending sound dalam TikTok/IG masa upload, atau bagi saya
   satu track MP3 dan saya masukkan sebagai bed (~0.3 volume, entry pada beat).
2. **Teks**: semua ayat boleh tukar ("SUDUT KOSONG / JADI MACAM NI", "FOLLOW UNTUK PART 2").
3. **Shot hasil akhir** cuma ada ~1.1 s yang bersih (sebelum tangan masuk frame), jadi hook dan reveal
   guna slow-mo pada shot yang sama. Kalau ada shot hasil akhir yang lebih panjang, reveal akan lebih kuat.

## Diperiksa

`hyperframes check`: 0 error. 2 info `content_overlap` pada 6.97 s. Ini sengaja, sebab teks
"Pasang stand" → "Level & laras" dan chip 3× → 8× crossfade di situ. Snapshot dah semak setiap
scene: teks tak bertindih dengan aircond atau badan, dan semuanya dalam safe zone TikTok/Reels.

Render final (`--quality delivery`) **belum dibuat**, ikut arahan abang: preview dulu.
