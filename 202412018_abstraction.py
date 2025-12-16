from abc import ABC, abstractmethod
import math


class Bentuk(ABC):

    @abstractmethod
    def luas(self):
        pass

    @abstractmethod
    def keliling(self):
        pass


class Lingkaran(Bentuk):

    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * (self.jari_jari ** 2)

    def keliling(self):
        return 2 * math.pi * self.jari_jari


# a. Menambahkan class Persegi
class Persegi(Bentuk):

    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi ** 2

    def keliling(self):
        return 4 * self.sisi


# c. Menambahkan parameter warna pada PersegiPanjang
class PersegiPanjang(Bentuk):

    def __init__(self, panjang, lebar, warna):
        self.panjang = panjang
        self.lebar = lebar
        self.warna = warna

    def luas(self):
        return self.panjang * self.lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)

    def info(self):
        return f"Persegi Panjang berwarna {self.warna}"


# =======================
# Contoh penggunaan objek
# =======================

lingkaran = Lingkaran(5)
persegi = Persegi(4)                       # b. Instansiasi Persegi
persegi_panjang = PersegiPanjang(4, 3, "Merah")

print(f"Luas Lingkaran: {lingkaran.luas():.2f}")
print(f"Keliling Lingkaran: {lingkaran.keliling():.2f}")

print(f"Luas Persegi: {persegi.luas()}")
print(f"Keliling Persegi: {persegi.keliling()}")

print(f"Luas Persegi Panjang: {persegi_panjang.luas()}")
print(f"Keliling Persegi Panjang: {persegi_panjang.keliling()}")
print(persegi_panjang.info())