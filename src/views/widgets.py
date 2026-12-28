from customtkinter import CTk as ctk
from customtkinter import CTkFrame, CTkLabel, CTkButton, CTkOptionMenu, CTkSwitch

from src.utils.color import set_color

class Widgets:
    def frameGFX(self,bg=set_color("label_corner_color"),fg=set_color("label_color")):

        return CTkFrame(
            self,
            fg_color=fg,
            border_width=1,
            border_color=bg,
            corner_radius=15
        )
    
    def labelGFX(self,frame,text,text_color=1,font=1):
        if font == 1:
            font = ("Segoe UI", 15, "bold")
        elif font == 2:
            font = ("Consolas", 15, "bold")
        elif font == 3:
            font = ("Arial", 30)
            
        if text_color == 1:
            text_color = set_color("text_color")
        elif text_color == 2:
            text_color = set_color("text_color2")
            
        
        return CTkLabel(
            frame,
            text=text,
            text_color=text_color,
            fg_color="transparent",
            anchor="center",
            font=font
        )
    
    def buttonGFX(self,frame=None,text="",command=None):
        if frame == None:frame = self
        
        return CTkButton(
            frame,
            text=text,
            fg_color=set_color("buton_color"),
            hover_color=set_color("buton_hover_color"),
            corner_radius=15,
            font=('Bahnschrift SemiBold Condensed', 25),
            command=command
        )
    
    def optionMenuGFX(self, frame, values, variable, command=None):
        if frame == None:frame = self

        return CTkOptionMenu(
            frame,
            values=values,
            variable=variable,
            command=command,
            fg_color=set_color("buton_color"),
            button_color=set_color("buton_color"),
            button_hover_color=set_color("buton_hover_color"),
            dropdown_fg_color=set_color("label_color"),
            dropdown_hover_color=set_color("label_hover_color")
        )

    def switchGFX(self, frame=None, text="", variable=None, command=None):
        if frame == None:frame = self

        return CTkSwitch(
            frame,
            text=text,
            variable=variable,
            command=command,
            text_color=set_color("text_color"),
            progress_color=set_color("buton_color"),
            button_color=set_color("buton_color"),
            button_hover_color=set_color("buton_hover_color")
        )

    def hr(self,master=None):
        if master == None:master = self

        return CTkFrame(master, height=2, fg_color="white")