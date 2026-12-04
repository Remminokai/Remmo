# Template gaya video abang (diluluskan: Sump Akuarium Part 1)

Guna fail ni sebagai titik mula untuk projek seterusnya. Salin folder `video-edit/`, tukar footage,
cut dan teks, dan kekalkan rupa, bunyi dan workflow di bawah.

## Workflow

1. **Footage**: Google Drive folder → download (`drive.usercontent.google.com/download?id=…&confirm=t`).
2. **Proxy**: 1080×1920, 30 fps, H.264, keyframe tiap 1 s (`-g 30`). Untuk final, encode terus dari
   fail 4K asal dengan `-preset slow -crf 14 -g 30`.
3. **Transcribe**: `hyperframes transcribe <wav> --engine whisper --model large-v3 --language ms`.
   Kalau Whisper keluarkan "Terima kasih kerana menonton" atau "Jangan lupa berlangganan" atas
   bunyi senyap, itu halusinasi: anggap klip tu tiada dialog. Semak juga dengan `silencedetect`.
4. **Edit**: buang dead air dan aksi berulang guna cut + speed ramp (`data-playback-rate` 3–10×).
5. **Preview dulu**: `hyperframes render --quality draft`. **Jangan render final** sebelum abang setuju.
6. **Final**: `hyperframes render --quality delivery`.

## Struktur (~29 s, 9:16)

| Beat | Isi |
|---|---|
| Hook 0–2.4 s | Hasil akhir dulu + headline 2 baris ("SUDUT KOSONG / JADI MACAM NI"). Frame 0 = thumbnail. |
| Sebelum | Chip "SEBELUM" + "KOSONG." |
| Step 01/02/03 | Kad bernombor + chip kelajuan (3×, 8×, 4×, 10×) |
| Badge | "✓ STAND SIAP" dengan tick yang dilukis |
| Reveal | Flash + punch-out, "SUMP SIAP." + "✓ item ✓ item" + pill "FOLLOW UNTUK PART 2" |

## Rupa

- **Font**: Archivo Black (headline, nombor), Montserrat 800 (label).
- **Warna**: ink `#0e1a1c`, aqua `#2ee6c5`, teal gelap `#04473f` (perkataan aksen, kontras AA atas dinding).
- **Kad step**: plate putih `rgba(255,255,255,.92)`, radius 40, shadow lembut. Kotak nombor gelap 132 px.
- **Kedudukan**: teks dalam jalur dinding **y ≈ 560–900** (bawah aircond, atas stand), x 120–888.
- **Progress bar**: 4 titik pada y 560, isi linear sepanjang step.
- **Gerakan**:
  - whip pan (x ±260, 0.13 s in / 0.3 s expo.out);
  - flash putih (0.1 s);
  - punch-in 1.12–1.32× pada wrapper `#cam`;
  - kad masuk dengan `back.out`, keluar 40–50% lebih pendek.

## Bunyi

- **Muzik**: lofi tenang (MusicGen, `assets/bgm/calm_lofi.wav`) pada volume 0.45, fade-in 0.4 s,
  fade-out 1.8 s. Alternatif: `calm_ambient.wav`.
  - Prompt lofi: "calm chill lofi beat, soft mellow electric piano chords, warm pads, gentle soft
    drums, relaxing, peaceful, 78 bpm".
- **SFX** (`assets/sfx/`, Pixabay). Setiap SFX diletak supaya peak bunyi jatuh 1 frame selepas visual.

  | Bunyi | Bila | Volume |
  |---|---|---|
  | `impact-bass-1` | hook & reveal | 0.55–0.6 |
  | `whoosh` / `whoosh-cinematic` (bergilir) | setiap whip / transition | — |
  | `click-soft` | chip kelajuan muncul atau bertukar | — |
  | `pop` | badge & CTA | — |
  | `riser` | 3.4 s naik ke reveal | 0.45 |
  | `sparkle` | masa reveal | 0.35 |

- **Sasaran mix**: kira-kira −16 LUFS, true peak −1 dBTP.

## Network yang perlu (environment "remmo")

`drive.google.com`, `drive.usercontent.google.com`, `huggingface.co`, `us.aws.cdn.hf.co`.

Untuk HuggingFace, set `HF_HUB_DISABLE_XET=1` masa download model.
