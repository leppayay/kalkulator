def konversi_detik(total_detik):
    if total_detik < 0:
        raise ValueError("Masukkan jumlah detik non-negatif.")
    hari = total_detik // (60 * 60 * 24)
    sisa = total_detik % (60 * 60 * 24)

    jam = sisa // (60 * 60)
    sisa = sisa % (60 * 60)

    menit = sisa // 60
    detik = sisa % 60

    return hari, jam, menit, detik

if __name__ == "__main__":
    nilai = input("detik : ")
    try:
        total = int(nilai)
        hari, jam, menit, detik = konversi_detik(total)
        print(f"{total} detik = {hari} hari, {jam} jam, {menit} menit, {detik} detik")
    except ValueError:
        print("Input tidak valid. Masukkan bilangan bulat non-negatif.")
