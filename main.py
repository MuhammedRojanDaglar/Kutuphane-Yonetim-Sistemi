from kitap import Kitap, Roman
from kutuphane import Kutuphane
from odunc import OduncSorgu
from veritabani import Veritabani
print("Kütüphane sistemi başlatıldı.")
db = Veritabani()

kutuphane = Kutuphane(db)

odunc = OduncSorgu(db)

kitap1 = Kitap("Suç ve Ceza", "Dostoyevski")
roman1 = Roman("Kürk Mantolu Madonna",
               "Sabahattin Ali",
               "Roman")

kutuphane.kitap_ekle(kitap1)
kutuphane.kitap_ekle(roman1)

print("Kütüphanedeki kitaplar:")

for kitap in kutuphane.tum_kitaplar():
    print(f"{kitap.ad} - {kitap.yazar}")

odunc.odunc_al("Suç ve Ceza")

print("\nSuç ve Ceza ödünç alındı.")

odunc.iade_et("Suç ve Ceza")

print("Suç ve Ceza iade edildi.")