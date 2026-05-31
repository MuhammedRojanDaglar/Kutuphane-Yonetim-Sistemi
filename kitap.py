class Kitap:
    def __init__(self, ad, yazar):
        self.ad = ad 
        self.yazar = yazar 
        self.durum = "müsait"  
 
class Roman(Kitap):
    def __init__(self, ad, yazar, tur):
        Kitap.__init__(self, ad, yazar)
        self.tur = tur