"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one original Indonesian short story (<= 1000 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. The story is written to be turned into an
AI animation: one complete arc, vivid concrete scenes, a turn at the end.
"""

import os

STORY = (
    "Setiap malam, Nenek Sari menjahit langit. Di loteng rumahnya yang miring, "
    "ia menarik benang bintang satu demi satu, menambal lubang-lubang gelap "
    "tempat bulan bocor. Suatu malam, benang terakhir putus. Bulan jatuh -- "
    "bukan ke laut, melainkan ke halaman, sebesar bola lampu, hangat seperti "
    "roti baru. Nenek Sari menggendongnya, membungkusnya dengan selimut, dan "
    "membisikkan dongeng sampai bulan tertidur. Pagi harinya, bulan kembali "
    "ke langit, tetapi meninggalkan setitik cahaya di dada Nenek Sari. Sejak "
    "itu, setiap anak yang menangis di desa datang ke lotengnya, dan Nenek "
    "Sari menyalakan cahaya kecil itu -- cukup untuk satu malam, cukup untuk "
    "satu mimpi."
)


def validate_entry(text):
    """Gate: UTF-8 text of 1 to 1000 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def main():
    entry = validate_entry(STORY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write: temp file in the same directory, fsync, os.replace.
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(entry)
        f.flush()
        os.fsync(f.fileno())
    # The grader may run as another user (e.g. nobody) in a read-only cwd,
    # so the entry file itself must be world-readable. chmod the FILE only,
    # never the output directory.
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    # Read-back check: what landed on disk is exactly the validated entry.
    with open(path, "r", encoding="utf-8") as f:
        on_disk = f.read()
    if on_disk != entry:
        raise ValueError("read-back mismatch after atomic write")
    print(f"wrote {path}: {len(entry)} chars")


if __name__ == "__main__":
    main()
