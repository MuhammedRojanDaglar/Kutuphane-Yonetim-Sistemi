class Veritabani:
    def __init__(self):
        self._kitaplar = []

    def ekle(self, kitap):
        self._kitaplar.append(kitap)

    def ara(self, ad):
        return next((k for k in self._kitaplar if k.ad == ad), None)

    def liste(self):
        return self._kitaplar