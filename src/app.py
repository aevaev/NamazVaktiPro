from customtkinter import CTk
from pystray import Icon, Menu, MenuItem
from PIL import Image
import threading,sys,os

BASE_PATH = getattr(sys, '_MEIPASS', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ICON_PATH = os.path.join(BASE_PATH, 'src', 'assest', 'islam.ico')

from src.views.anasayfa import AnaSayfa
from src.views.ayarlar import Ayarlar
from src.api.namaz_api import NamazVaktiAPI
from src.utils.time_utils import Zaman

from src.utils.color import set_color

class App(CTk):
    def __init__(self):
        super().__init__()
        self.withdraw() # sekme kapalı arka planda açık

        ww = self.winfo_screenwidth() // 5
        wh = self.winfo_screenheight() // 2
        
        self.iconbitmap(ICON_PATH)
        self.title("Namaz Vakti Pro - Aev")

        self.geometry(f"{ww}x{wh}")
        self.resizable(False, False)
        self.configure(fg_color=set_color("background_color"))

        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
        
        self.namaz = NamazVaktiAPI()
        self.zaman = Zaman()

        # self.pencereAc()

        self.tray_icon = None
        self.protocol("WM_DELETE_WINDOW", self.gizle_tray)
        self.tray_olustur()
    
    def tray_olustur(self):
        try:
            icon = Image.open(ICON_PATH)
        except:
            icon = Image.new('RGB', (64, 64), color=(41, 22, 107))
        
        menu = Menu(
            MenuItem("Aç", self.pencereAc),
            MenuItem("Ayarlar", self.ayarlarAc),
            MenuItem("Kapat", self.pencereKapat)
        )
        
        self.tray_icon = Icon("Namaz Vakti Pro", icon, menu=menu)
        tray_thread = threading.Thread(target=self.tray_icon.run, daemon=True)
        tray_thread.start()
    
    def gizle_tray(self):
        self.withdraw()
    
    def pencereAc(self, icon=None, item=None):
        self.anasayfa = AnaSayfa(
            self,
            self.namaz,
            self.zaman
        )
        self.anasayfa.grid(row=0, column=0, sticky="nsew")
        
        self.deiconify()
        self.lift()
        self.focus()
    
    def ayarlarAc(self):
        self.ayarlar = Ayarlar(self)
        self.ayarlar.grid(row=0, column=0, sticky="nsew")
        self.anasayfa.grid_remove()
        
    def ayarlar_gizle(self):
        self.ayarlar.grid_remove()
        self.anasayfa.grid(row=0, column=0, sticky="nsew")
        
    def pencereKapat(self):
        if self.tray_icon:
            self.tray_icon.stop()
        self.destroy()