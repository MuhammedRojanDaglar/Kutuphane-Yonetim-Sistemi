import pytest
from unittest.mock import Mock
from models.kitap import Kitap
from services.kutuphane import Kutuphane
from services.odunc import OduncSorgu
from services.veritabani import Veritabani
"-----------------------------------------------------------------------------"
# 1) Birim Testi ve Mock kullanım
def test_kitap_ekleme():
    mock_db = Mock()
    mock_db.ara.return_value = None
    
    kutuphane = Kutuphane(mock_db)
    yeni_kitap = Kitap("körlük", "Jose Saramago")
    
    kutuphane.kitap_ekle(yeni_kitap)
    mock_db.ekle.assert_called_once()

def test_odunc_islemi():
    # 1. Hazırlık: Sahte veritabanı (Mock) ve bir kitap oluştur
    sahte_db = Mock()
    kitap = Kitap("İnce Memed", "Yaşar Kemal")
    
    # Veritabanına 'İnce Memed' sorulursa bu kitabı ver diyoruz
    sahte_db.ara.return_value = kitap
    
    # 2. Çalıştırma: Servisi sahte db ile sorgula
    servis = OduncSorgu(sahte_db)
    servis.odunc_al("İnce Memed")
    
    # 3. Kontrol: Kitap gerçekten ödünç alındı mı
    assert kitap.durum == "ödünçte"

def test_ayni_kitap_eklenemez():
    mock_db = Mock()

    kitap = Kitap("Körlük", "Jose Saramago")

    mock_db.ara.return_value = kitap

    kutuphane = Kutuphane(mock_db)

    with pytest.raises(ValueError):
        kutuphane.kitap_ekle(kitap)

def test_bulunamayan_kitap_odunc_alinamaz():
    mock_db = Mock()

    mock_db.ara.return_value = None

    servis = OduncSorgu(mock_db)

    with pytest.raises(Exception):
        servis.odunc_al("Olmayan Kitap")
"-----------------------------------------------------------------------------"
# 2) Entegrasyon testleri
def test_odunc_veritabani_entegrasyon():
    from services.veritabani import Veritabani
    # Gerçek nesneleri oluşturuyoruz
    db = Veritabani()
    servis = OduncSorgu(db)
    kitap = Kitap("Suç ve Ceza", "Dostoyevski")
    
    # Sisteme gerçek bir kitap ekleyip ödünç alıyoruz
    db.ekle(kitap)
    servis.odunc_al("Suç ve Ceza")
    
    # Veritabanındaki kitabın durumunun değiştiğini doğruluyoruz
    assert db.ara("Suç ve Ceza").durum == "ödünçte"

def test_kutuphane_veritabani_entegrasyon():
    from services.veritabani import Veritabani
    db = Veritabani()
    kutuphane = Kutuphane(db)
    kitap = Kitap("Hayat Bilgisi", "Rojan Dağlar")
    
    kutuphane.kitap_ekle(kitap)
    assert len(kutuphane.tum_kitaplar()) == 1 

def test_veritabani_ara_entegrasyon():
    from services.veritabani import Veritabani

    db = Veritabani()

    kitap = Kitap("1984", "George Orwell")

    db.ekle(kitap)

    sonuc = db.ara("1984")

    assert sonuc == kitap

def test_kitap_kutuphane_veritabani_entegrasyon():
    from services.veritabani import Veritabani

    db = Veritabani()

    kutuphane = Kutuphane(db)

    kitap = Kitap("Dönüşüm", "Kafka")

    kutuphane.kitap_ekle(kitap)

    bulunan = db.ara("Dönüşüm")

    assert bulunan.ad == "Dönüşüm"

def test_tam_sistem_entegrasyon():
    from services.veritabani import Veritabani

    db = Veritabani()

    kutuphane = Kutuphane(db)

    odunc = OduncSorgu(db)

    kitap = Kitap("Satranç", "Stefan Zweig")

    kutuphane.kitap_ekle(kitap)

    odunc.odunc_al("Satranç")

    sonuc = db.ara("Satranç")

    assert sonuc.durum == "ödünçte"

"-----------------------------------------------------------------------------"
# 3) Sistem testleri
def test_kutuphane_odunc_sistemi():
    from services.veritabani import Veritabani
    db = Veritabani()
    kutuphane = Kutuphane(db)
    odunc_servisi = OduncSorgu(db)
    
    kitap = Kitap("Simyacı", "Paulo Coelho")
    kutuphane.kitap_ekle(kitap)
    
    odunc_servisi.odunc_al("Simyacı")
    assert kitap.durum == "ödünçte"

def test_kutuphane_odunc_iade_sistemi():
    from services.veritabani import Veritabani
    db = Veritabani()
    kutuphane = Kutuphane(db)
    odunc_servisi = OduncSorgu(db)
    
    kitap = Kitap("Kürk Mantolu Madonna", "Sabahattin Ali")
    kutuphane.kitap_ekle(kitap)
    
    odunc_servisi.odunc_al("Kürk Mantolu Madonna")
    odunc_servisi.iade_et("Kürk Mantolu Madonna")
    
    assert kitap.durum == "müsait"

def test_kutuphane_odunc_alinamayan_kitap():
    from services.veritabani import Veritabani
    db = Veritabani()
    kutuphane = Kutuphane(db)
    odunc_servisi = OduncSorgu(db)
    
    kitap = Kitap("Sefiller", "Victor Hugo")
    kutuphane.kitap_ekle(kitap)
    
    odunc_servisi.odunc_al("Sefiller")
    assert kitap.durum == "ödünçte"

def test_kutuphane_liste_sistemi():
    from services.veritabani import Veritabani
    db = Veritabani()
    kutuphane = Kutuphane(db)
    
    # Senaryo: Birden fazla kitap ekle ve listenin boyutunu kontrol et
    kutuphane.kitap_ekle(Kitap("Sefiller", "Victor Hugo"))
    kutuphane.kitap_ekle(Kitap("Suç ve Ceza", "Dostoyevski"))
    
    liste = kutuphane.tum_kitaplar()
    
    # Kontrol: Listede gerçekten 2 kitap var mı?
    assert len(liste) == 2

"-----------------------------------------------------------------------------"
def test_roman_kalitim():
    from models.kitap import Roman

    roman = Roman("Kürk Mantolu Madonna",
                  "Sabahattin Ali",
                  "Roman")

    assert roman.ad == "Kürk Mantolu Madonna"
    assert roman.yazar == "Sabahattin Ali"
    assert roman.tur == "Roman"
    assert roman.durum == "müsait"
"-----------------------------------------------------------------------------"