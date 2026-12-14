# AFRENO CYBER TOOLKIT V1.0

Toolbox terminal Python untuk Android/Termux dengan tampilan cyber hijau.

## Fitur
- Informasi IP lokal dan IP publik
- Pemeriksaan koneksi internet
- DNS lookup
- Ping host
- Pemeriksaan port TCP umum
- Pemeriksaan subnet terbatas (TCP port 80)
- Informasi sistem Android/Termux
- Monitoring koneksi TCP port 443

## Instalasi di Termux

```bash
pkg update -y && pkg upgrade -y
pkg install -y git
git clone https://github.com/USERNAME/afreno-cyber-toolkit.git
cd afreno-cyber-toolkit
bash install.sh
python afreno.py
```
## jika terjadi erorr

'''bash 
cd Afreno-blackhat
nano install.sh
cari baris: pkg install -y python iputils git
ubah menjadi: pkg install -y python inetutils git
'''

## Catatan penggunaan
Gunakan fitur pemindaian hanya pada perangkat, server, atau jaringan milik sendiri atau yang secara jelas mengizinkan pengujian. Hasil pemindaian port dapat dipengaruhi firewall, NAT, dan konfigurasi jaringan. Network Scanner pada versi ini hanya memeriksa TCP port 80; perangkat yang tidak membuka port tersebut tidak akan muncul.

Tool ini untuk diagnostik dan pembelajaran jaringan. Bukan alat untuk membobol akun, mengambil data, atau mengakses sistem tanpa izin.

## Lisensi
MIT. Lihat file `LICENSE`.
