from customtkinter import CTkFrame, CTkLabel
from src.views.widgets import Widgets
from src.views.bildirim import Bildirim
from src.core.config import namazVaktiProConfig,configDegistir
from src.api.namaz_api import NamazVaktiAPI

from tkinter import StringVar, BooleanVar

class Ayarlar(CTkFrame,Widgets,NamazVaktiAPI):
    def __init__(self, master):
        CTkFrame.__init__(self, master, fg_color="transparent")
        NamazVaktiAPI.__init__(self)

        self.columnconfigure([0,1,2], weight=1)
        
        self.icerik()

    def icerik(self):
        self.labelGFX(self, "Ayarlar").grid(row=0, column=1, pady=10)
        self.rowconfigure(4, weight=1)
        
        self.il_ilceSec = self.frameGFX()
        self.il_ilceSec.grid(row=1, column=0, columnspan=3)

        def ilceGetir(value):
            self.ilceler = [i["ad"] for i in self.getirIlce(value)]
            self.ilce.configure(values=self.ilceler)

        def ilDegistir(value):
            ilceGetir(value)
            configDegistir(value, self.ilce.get())

        def ilceDegistir(value):
            configDegistir(self.il.get(), value)

        self.iller = [i["ad"] for i in self.getirSehir()]
        self.il_baslangic = namazVaktiProConfig()["il"]
        self.ilceler = [i["ad"] for i in self.getirIlce(self.il_baslangic)]
        
        self.il = self.optionMenuGFX(
            self.il_ilceSec,
            values=self.iller,
            variable=StringVar(value=self.il_baslangic),
            command=ilDegistir
        )
        self.il.grid(row=0, column=0, padx=10, pady=10)
        
        self.ilce = self.optionMenuGFX(
            self.il_ilceSec,
            values=self.ilceler,
            variable=StringVar(value=namazVaktiProConfig()["ilce"]),
            command=ilceDegistir
        )
        self.ilce.grid(row=1, column=0, padx=10, pady=10)

        bildirimVar = BooleanVar(value=namazVaktiProConfig()["bildirim"])

        def bildirim_degistir():
            configDegistir(bildirim=bildirimVar.get())

        self.bildirimSwitch = self.switchGFX(
            self,
            text="Bildirim",
            variable=bildirimVar,
            command=bildirim_degistir
        )

        self.bildirimSwitch.grid(row=2, column=1, padx=10, pady=10)

        def testBildirim():
            namaz = self.master.namaz
            vakitler = namaz.vakitler
            if not vakitler:
                return

            mevcutVakit = namaz.mevcutVakit()
            vakitAdi = mevcutVakit.get("vakit")

            try:
                sonrakiIndex = list(vakitler.keys()).index(vakitAdi) + 1
                sonrakiVakitAdi = list(vakitler.keys())[sonrakiIndex]
            except (ValueError, IndexError):
                sonrakiVakitAdi = list(vakitler.keys())[0]

            Bildirim(
                self,
                {
                    "vakitSaat": mevcutVakit["kalanSure"],
                    "saat": self.master.zaman.saat(False),
                    "vakit": vakitAdi,
                    "sonrakiVakit": vakitler[sonrakiVakitAdi],
                    "sonrakiVakitAdi": sonrakiVakitAdi,
                }
            )

        self.testButon = self.buttonGFX(
            self,
            text="Test Bildirim",
            command=testBildirim
        )
        self.testButon.grid(row=3, column=1, padx=10, pady=10)

        self.geriButon = self.buttonGFX(
            self,
            text="Geri",
            command=self.geri_don
        )
        self.geriButon.grid(row=4, column=1, padx=10, pady=20, sticky="s")
        
    def geri_don(self):
        self.master.ayarlar_gizle()