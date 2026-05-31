class OduncSorgu:
    def __init__(self, db):
        self.db = db

    def odunc_al(self, ad):
        kitap = self.db.ara(ad)
        if not kitap or kitap.durum != "müsait":
            raise Exception("kitap ödünç alınmış")
        kitap.durum = "ödünçte"

    def iade_et(self, ad):
        kitap = self.db.ara(ad)
        if kitap:
            kitap.durum = "müsait"
        