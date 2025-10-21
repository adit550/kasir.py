# Program: Hitung Nilai dengan Rate

RATE = 1.1  # Gunakan huruf besar untuk konstanta

def hitung(x: float) -> float:
    """Menghitung nilai akhir setelah dikalikan dengan RATE."""
    return x * RATE

# Contoh penggunaan:
if __name__ == "__main__":
    hasil = hitung(100)
    print(f"Hasil perhitungan: {hasil}")

