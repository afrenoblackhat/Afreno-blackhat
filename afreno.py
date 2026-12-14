#!/usr/bin/env python3
"""AFRENO CYBER TOOLKIT - educational network diagnostics for authorized systems."""

import concurrent.futures
import ipaddress
import os
import platform
import shutil
import socket
import subprocess
import time
import urllib.request

G = "\033[92m"
R = "\033[91m"
C = "\033[96m"
Y = "\033[93m"
W = "\033[97m"
RESET = "\033[0m"

def clear():
    os.system("clear" if os.name == "posix" else "cls")

def header():
    clear()
    print(G + r"""
    █████╗ ███████╗██████╗ ███████╗███╗   ██╗
   ██╔══██╗██╔════╝██╔══██╗██╔════╝████╗  ██║
   ███████║█████╗  ██████╔╝█████╗  ██╔██╗ ██║
   ██╔══██║██╔══╝  ██╔══██╗██╔══╝  ██║╚██╗██║
   ██║  ██║███████╗██║  ██║███████╗██║ ╚████║
   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═══╝
    """ + RESET)
    print(C + "       AFRENO CYBER TOOLKIT V1.0" + RESET)
    print(Y + "       PERSONAL NETWORK TOOLBOX" + RESET)
    print("-" * 43)

def local_ip():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("192.0.2.1", 80))
        return sock.getsockname()[0]
    except OSError:
        return "Tidak tersedia"
    finally:
        sock.close()

def public_ip():
    try:
        req = urllib.request.Request(
            "https://api.ipify.org",
            headers={"User-Agent": "AfrenoToolkit/1.0"}
        )
        with urllib.request.urlopen(req, timeout=5) as response:
            return response.read().decode().strip()
    except Exception:
        return "Gagal mengambil IP publik"

def internet_check():
    try:
        socket.create_connection(("1.1.1.1", 443), timeout=4).close()
        print(G + "[ONLINE] Internet terhubung" + RESET)
    except OSError:
        print(R + "[OFFLINE] Internet tidak terhubung" + RESET)

def network_info():
    header()
    print(C + "NETWORK INFORMATION\n" + RESET)
    print("IP Lokal  :", local_ip())
    print("IP Publik :", public_ip())
    print("Hostname  :", socket.gethostname())
    internet_check()
    input("\nTekan Enter...")

def dns_lookup():
    header()
    domain = input("Masukkan domain: ").strip()
    if not domain:
        return
    try:
        addresses = sorted({item[4][0] for item in socket.getaddrinfo(domain, None)})
        print(G + "\nHASIL DNS:" + RESET)
        for address in addresses:
            print(" -", address)
    except (socket.gaierror, OSError) as error:
        print(R + "DNS gagal: " + str(error) + RESET)
    input("\nTekan Enter...")

def ping_host():
    header()
    host = input("Masukkan host/IP: ").strip()
    ping = shutil.which("ping")
    if not host:
        return
    if not ping:
        print(R + "Perintah ping tidak tersedia. Instal paket iputils." + RESET)
    else:
        # One hostname/IP and a fixed count; no shell is used.
        subprocess.run([ping, "-c", "4", host], check=False)
    input("\nTekan Enter...")

def port_scan():
    header()
    host = input("IP/domain target milikmu atau yang kamu izinkan: ").strip()
    if not host:
        return
    ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3306, 8080, 8443]
    print(Y + "\nMemeriksa port umum...\n" + RESET)
    try:
        ip = socket.gethostbyname(host)
        print("Target:", ip)
        for port in ports:
            with socket.socket() as sock:
                sock.settimeout(0.7)
                result = sock.connect_ex((ip, port))
            if result == 0:
                print(G + f"[OPEN] Port {port}" + RESET)
            else:
                print(W + f"[CLOSED/FILTERED] Port {port}" + RESET)
    except (socket.gaierror, OSError) as error:
        print(R + "Error: " + str(error) + RESET)
    input("\nTekan Enter...")

def subnet_scan():
    header()
    print(Y + "Gunakan hanya pada jaringan milikmu sendiri/yang diizinkan.\n" + RESET)
    raw_network = input("Subnet (contoh 192.168.1.0/24): ").strip()
    try:
        network = ipaddress.ip_network(raw_network, strict=False)
        if network.num_addresses > 256:
            print(R + "Maksimal 256 alamat per scan." + RESET)
            input("\nTekan Enter...")
            return

        print(Y + "\nMemeriksa perangkat yang menerima koneksi TCP port 80...\n" + RESET)

        def check(address):
            try:
                with socket.socket() as sock:
                    sock.settimeout(0.4)
                    if sock.connect_ex((str(address), 80)) == 0:
                        return str(address)
            except OSError:
                pass
            return None

        with concurrent.futures.ThreadPoolExecutor(max_workers=30) as pool:
            found = [item for item in pool.map(check, network.hosts()) if item]

        if found:
            for address in found:
                print(G + "[HTTP PORT OPEN] " + address + RESET)
        else:
            print("Tidak ada host yang merespons pada port 80.")
        print(Y + "Catatan: ini bukan deteksi semua perangkat aktif." + RESET)
    except ValueError:
        print(R + "Format subnet tidak valid." + RESET)
    input("\nTekan Enter...")

def system_info():
    header()
    print(C + "ANDROID / PYTHON SYSTEM INFORMATION\n" + RESET)
    print("OS         :", platform.system())
    print("Versi      :", platform.release())
    print("Arsitektur :", platform.machine())
    print("Python     :", platform.python_version())
    print("Hostname   :", socket.gethostname())
    print("IP Lokal   :", local_ip())
    for prop in ("ro.product.model", "ro.build.version.release"):
        getprop = shutil.which("getprop")
        if getprop:
            try:
                value = subprocess.check_output([getprop, prop], text=True, timeout=3).strip()
                print(prop, ":", value or "Tidak tersedia")
            except (subprocess.SubprocessError, OSError):
                pass
    input("\nTekan Enter...")

def monitor():
    header()
    host = input("Host untuk dimonitor (contoh 1.1.1.1): ").strip()
    if not host:
        return
    print(Y + "Monitoring koneksi TCP port 443 sebanyak 10 kali.\n" + RESET)
    try:
        for _ in range(10):
            start = time.time()
            try:
                with socket.create_connection((host, 443), timeout=3):
                    elapsed = (time.time() - start) * 1000
                print(G + f"[ONLINE] {host} - {elapsed:.1f} ms" + RESET)
            except OSError:
                print(R + f"[UNREACHABLE] {host}" + RESET)
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nMonitoring dihentikan.")
    input("\nTekan Enter...")

def main():
    actions = {
        "1": network_info,
        "2": lambda: (header(), internet_check(), input("\nTekan Enter...")),
        "3": dns_lookup,
        "4": ping_host,
        "5": port_scan,
        "6": subnet_scan,
        "7": system_info,
        "8": monitor,
    }
    while True:
        header()
        print(G + """
 [1] Informasi IP & Jaringan
 [2] Cek koneksi internet
 [3] DNS Lookup
 [4] Ping Host
 [5] Port Scanner
 [6] Network Scanner (TCP port 80)
 [7] Informasi Sistem Android
 [8] Network Monitor
 [0] Keluar
        """ + RESET)
        choice = input("AFRENO@TERMUX > ").strip()
        if choice == "0":
            print(G + "\nAFRENO TOOLKIT SHUTDOWN..." + RESET)
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print(R + "Pilihan tidak tersedia!" + RESET)
            time.sleep(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nAFRENO TOOLKIT CLOSED")
