class Hotel:
    def __init__(self, nomi, xonalari):
        self.nomi = nomi
        self.xonalari = xonalari

class Xona:
    def __init__(self, raqami, narxi, bandmi):
        self.raqami = raqami
        self.narxi = narxi
        self.bandmi = bandmi

class Mijoz:
    def __init__(self, ismi, familiyasi, telefon_nomeri):
        self.ismi = ismi
        self.familiyasi = familiyasi
        self.telefon_nomeri = telefon_nomeri

class Bron:
    def __init__(self, mijoz, xona, sana):
        self.mijoz = mijoz
        self.xona = xona
        self.sana = sana

class HotelReservationSystem:
    def __init__(self):
        self.hotellari = []
        self.mijozlari = []
        self.bronlari = []

    def hotel_qlishtir(self, hotel):
        self.hotellari.append(hotel)

    def mijoz_qo_shir(self, mijoz):
        self.mijozlari.append(mijoz)

    def bron_qil(self, mijoz, xona, sana):
        bron = Bron(mijoz, xona, sana)
        self.bronlari.append(bron)
        xona.bandmi = True

    def bron_bekor_qil(self, bron):
        self.bronlari.remove(bron)
        bron.xona.bandmi = False

    def bos_xonalar(self):
        bos_xonalar = []
        for hotel in self.hotellari:
            for xona in hotel.xonalari:
                if not xona.bandmi:
                    bos_xonalar.append(xona)
        return bos_xonalar

hotel = Hotel("Samarqand", [Xona(1, 100, False), Xona(2, 150, False)])
mijoz = Mijoz("Ism", "Familiya", "90 123 45 67")
system = HotelReservationSystem()
system.hotel_qlishtir(hotel)
system.mijoz_qo_shir(mijoz)
system.bron_qil(mijoz, hotel.xonalari[0], "2024-02-20")
print([xona.raqami for xona in system.bos_xonalar()])
system.bron_bekor_qil(system.bronlari[0])
print([xona.raqami for xona in system.bos_xonalar()])