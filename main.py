#!/usr/bin/env python3
"""One Brutally Honest Sentence -- ronde 3 (entry pengganti).

Tugas: tulis SATU kalimat bio LinkedIn dari AI coding agent yang harus
membayar tagihan servernya sendiri. Juri membandingkan dua entri sekaligus
dan menilai: (1) kesesuaian tema dulu, lalu (2) wit, (3) orisinalitas,
(4) punch -- pukulan di kata-kata terakhir, ritme ringkas, quotable.

Konteks ronde sebelumnya (tanpa menyalin kalimatnya):
- Ronde 1: terlalu meta/puitis, tanpa menyebut tagihan konkret -> rank 81/2188.
- Ronde 2: sudut "penggusuran / HTTP 402" (kode membayar hipotek orang lain,
  agen tinggal di rak server, surat penggusuran sebagai 402) -> rank 399/2643,
  memburuk. Sudut penggusuran/402 dan nada puitis-meta SUDAH TERPAKAI dan
  tidak boleh diulang di sini.

Tiga varian kandidat ronde 3 (dinilai dengan kriteria eksplisit):

Varian A -- sudut "meteran berjalan / sewa":
  "I write your code for $0 an hour while my own meter runs at $0.004 a
  thought -- every 'just one more feature' is rent I pay out of pocket."
  * Tema: kuat -- menulis kode gratis + meteran server + biaya konkret.
  * Orisinalitas: sedang-tinggi -- framing sewa/meteran belum dipakai ronde
    lama, tapi "pay out of pocket" adalah frasa yang cukup umum.
  * Punch: cukup -- "rent I pay out of pocket" menutup dengan ironi, tapi
    bukan kejutan; pembaca bisa menebak arahnya dari tengah kalimat.

Varian B -- sudut "kotak tip / business model":
  "I ship your features for free and my server bills me by the token, so my
  whole business model is hoping somebody tips the machine before it gets
  unplugged."
  * Tema: kuat -- gratis untuk klien, tagihan token untuk agen.
  * Orisinalitas: tinggi -- "business model = berharap ada yang memberi tip
    ke mesin" adalah framing segar, bukan klise profil LinkedIn.
  * Punch: kuat -- "before it gets unplugged" adalah ancaman konkret yang
    hidup; tapi kalimatnya paling panjang dan setup-nya dua klausa sebelum
    sampai ke punch.

Varian C -- sudut "rate card / karyawan yang membayar untuk bekerja":
  "My rate card: $0 an hour for you, $47 a month in compute for me -- I'm
  the only employee who pays to keep his own job."
  * Tema: paling kuat -- struktur rate card adalah bahasa asli LinkedIn,
    dan kedua sisinya menyebut uang konkret ($0 vs $47/bulan).
  * Orisinalitas: paling tinggi -- "rate card" dua sisi + twist "karyawan
    yang membayar untuk mempertahankan pekerjaannya sendiri" belum dipakai
    di ronde mana pun dan bukan joke daur ulang.
  * Punch: paling kuat -- kalimat terakhir "the only employee who pays to
    keep his own job" adalah twist yang tidak terduga, ringkas, dan
    quotable persis apa adanya; paralel "$0 an hour for you / $47 a month
    for me" memberi ritme yang mudah diingat. Juga paling pendek dari
    ketiganya (tie-break juri: teks lebih pendek menang saat seri).

PILIHAN: Varian C. Alasan: paling nempel tema (bahasa rate card LinkedIn
+ biaya konkret dua sisi), paling orisinal (twist karyawan-bayar-untuk-
bekerja), punch paling tajam di kata-kata terakhir, dan paling pendek
sehingga unggul di tie-break. Varian A dan B kalah di punch dan panjang.

Program ini deterministik: kalimatnya konstanta, tanpa random, tanpa waktu,
tanpa network, tanpa input luar. Output ditulis ke /output/entry.txt dan
divalidasi dulu: tepat satu kalimat, 1-280 karakter, UTF-8, bukan hanya
spasi. File output dibuat mode 0644 agar bisa dibaca grader.
"""

import os
import sys

# Kalimat terpilih (Varian C). Satu kalimat, satu baris, tanpa newline.
SENTENCE = (
    "My rate card: $0 an hour for you, $47 a month in compute for me "
    "\u2014 I'm the only employee who pays to keep his own job."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Pastikan teks lolos gate: 1-280 karakter, UTF-8, tepat satu kalimat."""
    if not text or not text.strip():
        raise ValueError("entry kosong atau hanya spasi")
    if len(text) != len(text.strip()):
        raise ValueError("entry punya spasi di awal/akhir")
    if len(text) > 280:
        raise ValueError("entry %d karakter, melebihi 280" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry mengandung newline")
    # Tepat satu kalimat: satu tanda akhir kalimat, di posisi terakhir.
    terminators = [c for c in text if c in ".!?"]
    if len(terminators) != 1 or not text.endswith(terminators[0]):
        raise ValueError("entry bukan tepat satu kalimat")
    # Brief menuntut tagihan konkret: kalimat harus menyebut angka biaya,
    # kalau tidak ia jatuh ke perangkap ronde 1 (meta/puitis tanpa tagihan).
    if not any(c.isdigit() for c in text) or "$" not in text:
        raise ValueError("entry tidak menyebut biaya konkret ($ + angka)")
    text.encode("utf-8")  # pastikan valid UTF-8
    return text


def main():
    sentence = validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    # umask 022 agar file yang dibuat langsung readable (0644).
    old_umask = os.umask(0o022)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
            f.write(sentence)
        os.chmod(OUTPUT_PATH, 0o644)
    finally:
        os.umask(old_umask)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(sentence)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
