# Kitap sınıfı ve kalıtım yapısı
class Kitap:
    def __init__(self, ad, yazar):

        if not ad:
            raise ValueError("Kitap adı boş olamaz")

        if not yazar:
            raise ValueError("Yazar adı boş olamaz")

        self.ad = ad
        self.yazar = yazar
        self.durum = "müsait"


class Roman(Kitap):
    def __init__(self, ad, yazar, tur):
        Kitap.__init__(self, ad, yazar)
        self.tur = tur
 
class Roman(Kitap):
    def __init__(self, ad, yazar, tur):
        Kitap.__init__(self, ad, yazar)
        self.tur = tur