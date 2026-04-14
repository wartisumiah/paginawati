from pathlib import Path
import re

# GANTI ke folder tempat video dan file txt berada
folder = Path(r"D:\DATA 2TB\VIDEO")

# GANTI nama file txt kamu
txt_file = folder / "judul.txt"

# Baca judul dari txt
titles = [
    line.strip()
    for line in txt_file.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

# Ambil semua file mp4
videos = list(folder.glob("*.mp4"))

# Urutkan berdasarkan angka dalam kurung, contoh: #masjid (50).mp4
def ambil_nomor(nama_file):
    m = re.search(r"\((\d+)\)", nama_file)
    return int(m.group(1)) if m else 999999

videos = sorted(videos, key=lambda p: ambil_nomor(p.name))

# Cek jumlah
if len(videos) != len(titles):
    print(f"Jumlah video  : {len(videos)}")
    print(f"Jumlah judul  : {len(titles)}")
    print("ERROR: jumlah video dan jumlah judul tidak sama.")
    raise SystemExit

# Karakter yang tidak boleh di nama file Windows
def bersihkan_nama(nama):
    nama = re.sub(r'[<>:"/\\|?*]', '', nama)
    nama = re.sub(r"\s+", " ", nama).strip()
    return nama

# Rename
for video, judul in zip(videos, titles):
    judul_bersih = bersihkan_nama(judul)
    new_path = video.with_name(f"{judul_bersih}{video.suffix}")

    # Kalau nama tujuan sudah ada, kasih nomor otomatis
    if new_path.exists():
        i = 2
        while True:
            kandidat = video.with_name(f"{judul_bersih} ({i}){video.suffix}")
            if not kandidat.exists():
                new_path = kandidat
                break
            i += 1

    print(f"{video.name}  -->  {new_path.name}")
    video.rename(new_path)

print("Selesai rename semua file.")
