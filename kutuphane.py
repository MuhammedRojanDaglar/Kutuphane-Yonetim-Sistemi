class Kutuphane:
    def __init__(self, db):
        self.db = db 

    def kitap_ekle(self, kitap):
        if self.db.ara(kitap.ad):
            raise ValueError("Bu kitap zaten var")
        self.db.ekle(kitap)

    def tum_kitaplar(self):
        return self.db.liste() 