#!/data/data/com.termux/files/usr/bin/bash
set -e

echo "[AFRENO] Memeriksa paket yang dibutuhkan..."
if ! command -v pkg >/dev/null 2>&1; then
  echo "Script ini ditujukan untuk Termux Android."
  exit 1
fi

pkg update -y
pkg install -y python iputils git

echo
echo "[AFRENO] Instalasi selesai."
echo "Jalankan aplikasi dengan:"
echo "python afreno.py"
