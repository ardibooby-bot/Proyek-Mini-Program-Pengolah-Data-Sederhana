def baca_stok(nama_file: str) -> dict | None:
    # "Buat fungsi Python membaca file stok format: kode,nama,harga,stok. Return dict atau None."
    try:
        stok = {}
        with open(nama_file, 'r', encoding='utf-8') as f:
            for b in f:
                b = b.strip()
                if not b or b.startswith('#'): continue
                p = [x.strip() for x in b.split(',')]
                if len(p) == 4:
                    stok[p[0]] = {'nama': p[1], 'harga': int(p[2]), 'stok': int(p[3])}
        return stok
    except Exception as e:
        print(f"Error: {e}"); return None

def simpan_stok(stok: dict, nama_file: str) -> bool:
    # "Buat fungsi Python menyimpan dictionary stok ke file teks, return bool."
    try:
        with open(nama_file, 'w', encoding='utf-8') as f:
            f.write("# kode,nama,harga,stok\n")
            for k, v in stok.items(): f.write(f"{k},{v['nama']},{v['harga']},{v['stok']}\n")
        return True
    except Exception as e:
        print(f"Error: {e}"); return False

def tampilkan_stok(stok: dict) -> None:
    # "Buat fungsi Python menampilkan tabel stok: Kode, Nama, Harga, Stok."
    if not stok: print("Stok kosong."); return
    print(f"\n{'Kode':<6}{'Nama':<18}{'Harga':<9}{'Stok'}")
    print("-" * 40)
    for k, v in stok.items(): print(f"{k:<6}{v['nama']:<18}{v['harga']:<9}{v['stok']}")

def hitung_diskon(total: int) -> tuple[int, int]:
    # "Buat fungsi Python hitung diskon: 10% jika total>=100000, 5% jika>=50000, else 0%. Return (diskon, persen)."
    persen = 10 if total >= 100000 else (5 if total >= 50000 else 0)
    return int(total * persen / 100), persen

def proses_transaksi(stok: dict, keranjang: list) -> tuple[list, int, int, int]:
    # "Buat fungsi Python proses transaksi: cek kode & stok, kurangi stok, hitung subtotal & diskon."
    struk, total = [], 0
    for kode, qty in keranjang:
        if kode not in stok:
            print(f"Kode '{kode}' tidak ada."); continue
        item = stok[kode]
        if qty <= 0: continue
        if qty > item['stok']:
            print(f"Stok '{item['nama']}' kurang ({item['stok']})."); continue
        sub = item['harga'] * qty
        item['stok'] -= qty
        struk.append((item['nama'], qty, item['harga'], sub))
        total += sub
    diskon, persen = hitung_diskon(total)
    return struk, total, diskon, persen

def cetak_struk(struk: list, total: int, diskon: int, persen: int) -> None:
    # "Buat fungsi Python mencetak struk belanja dengan header MERAH PUTIH MART Jl. Padjajaran No. 23 Bandung, daftar item, total, diskon, grand total, dan ucapan terima kasih."
    print("\n" + "="*44)
    print("            MERAH PUTIH MART")
    print("       Jl. Padjajaran No. 23 Bandung")
    print("="*44)
    if not struk:
        print("Tidak ada item.")
        return
    for n, q, h, s in struk:
        print(f"{n:<16} {q} x {h:<7} = {s}")
    print("-" * 44)
    print(f"{'Total':<28}{total}")
    print(f"{'Diskon (' + str(persen) + '%)':<28}-{diskon}")
    print(f"{'Grand Total':<28}{total - diskon}")
    print("=" * 44)
    print("     Terima kasih telah berbelanja!")
    print("=" * 44)

def menu():
    # "Buat menu interaktif kasir: tampilkan stok, transaksi, simpan, keluar. Tangani input tidak valid."
    print("="*45)
    print("   MERAH PUTIH MART - KASIR TOKO")
    print("="*45)
    nama_file = input("Nama file stok: ").strip()
    stok = baca_stok(nama_file)
    if not stok:
        print("Stok kosong/gagal baca.")
        return

    while True:
        print("\n1.Stok 2.Transaksi 3.Simpan 4.Keluar")
        p = input("Pilih: ").strip()
        if p == "1":
            tampilkan_stok(stok)
        elif p == "2":
            keranjang = []
            print("Masukkan kode & jumlah ('selesai' untuk stop):")
            while True:
                kode = input("Kode: ").strip().upper()
                if kode == "SELESAI": break
                if kode not in stok:
                    print("Kode tidak ada."); continue
                try:
                    keranjang.append((kode, int(input("Jumlah: "))))
                except ValueError:
                    print("Harus angka.")
            if keranjang:
                cetak_struk(*proses_transaksi(stok, keranjang))
        elif p == "3":
            if simpan_stok(stok, nama_file):
                print("Stok tersimpan.")
        elif p == "4":
            print("Selesai."); break
        else:
            print("Tidak valid.")

if __name__ == "__main__":
    menu()