import tk
import customtkinter
import PIL
from tkinter import *
from customtkinter import *
from PIL import ImageTk, Image
import pywinstyles

NO = 0
O3 = 0
NO2 = 0
O2 = 0
O = 0
Cl = 0
ClO = 0

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)

def getNO(value):
    global NO
    NO = int(value)
    labelNO.configure(text=f"Spawn {int(value)} NO")

def getO3(value):
    global O3
    O3 = int(value)
    labelO3.configure(text=f"Spawn {int(value)} O₃")

def getNO2(value):
    global NO2
    NO2 = int(value)
    labelNO2.configure(text=f"Spawn {int(value)} NO₂")

def getO2(value):
    global O2
    O2 = int(value)
    labelO2.configure(text=f"Spawn {int(value)} O₂")

def getO(value):
    global O
    O = int(value)
    labelO.configure(text=f"Spawn {int(value)} O")

def getCl(value):
    global Cl
    Cl = int(value)
    labelCl.configure(text=f"Spawn {int(value)} Cl")

def getClO(value):
    global ClO
    ClO = int(value)
    labelClO.configure(text=f"Spawn {int(value)} ClO")

def run():
    app.destroy() 

app = CTk()
app.title("Ozone Decomposition Simulator")
app.iconbitmap(resource_path("icon.ico"))
app.resizable(False, False)
app.grid_columnconfigure(0, weight=1)
app.grid_rowconfigure(0, weight=1)
customtkinter.set_appearance_mode("light")
screen_width = app.winfo_screenwidth()
screen_height = app.winfo_screenheight()
x = int((screen_width - 800)/2)
y = int((screen_height - 800)/2)
app.update_idletasks()

app.geometry(f"800x800+{x}+{y}")


bg_image = PIL.Image.open(resource_path("sky.jpg"))
background_image = customtkinter.CTkImage(bg_image, size=(800, 800))

def bg_resizer(e):
    if e.widget is app:
        i = customtkinter.CTkImage(bg_image, size=(e.width, e.height))
        bg.configure(text="", image=i)

bg = customtkinter.CTkLabel(app, image = background_image)
bg.place(x = 0, y = 0, relwidth=1, relheight=1)


frameE = CTkFrame(master=app, width=300, height=700, fg_color="#ffffff", corner_radius=25, bg_color='#000001')
pywinstyles.set_opacity(frameE, color="#000001")
frameE.grid(row=0, column=1, padx=50, pady=(50, 50), sticky="nse")

labelNO = CTkLabel(master=frameE, text="Spawn 0 NO", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
labelNO.pack(anchor="w", pady=(50,5), padx=25)
sliderNO = CTkSlider(master=frameE, from_=0, to=50, number_of_steps=50, command=getNO)
sliderNO.pack(anchor="center", padx=25, pady=(5,5))
sliderNO.set(0)

labelNO2 = CTkLabel(master=frameE, text="Spawn 0 NO₂", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
labelNO2.pack(anchor="w", pady=(25,5), padx=25)
sliderNO2 = CTkSlider(master=frameE, from_=0, to=50, number_of_steps=50, command=getNO2)
sliderNO2.pack(anchor="center", padx=25, pady=(5,5))
sliderNO2.set(0)

labelCl = CTkLabel(master=frameE, text="Spawn 0 Cl", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
labelCl.pack(anchor="w", pady=(25,5), padx=25)
sliderCl = CTkSlider(master=frameE, from_=0, to=50, number_of_steps=50, command=getCl)
sliderCl.pack(anchor="center", padx=25, pady=(5,5))
sliderCl.set(0)

labelClO = CTkLabel(master=frameE, text="Spawn 0 ClO", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
labelClO.pack(anchor="w", pady=(25,5), padx=25)
sliderClO = CTkSlider(master=frameE, from_=0, to=50, number_of_steps=50, command=getClO)
sliderClO.pack(anchor="center", padx=25, pady=(5,5))
sliderClO.set(0)

labelO3 = CTkLabel(master=frameE, text="Spawn 0 O₃", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
labelO3.pack(anchor="w", pady=(25,5), padx=25)
sliderO3 = CTkSlider(master=frameE, from_=0, to=50, number_of_steps=50, command=getO3)
sliderO3.pack(anchor="center", padx=25, pady=(5,5))
sliderO3.set(0)

labelO = CTkLabel(master=frameE, text="Spawn 0 O", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
labelO.pack(anchor="w", pady=(25,5), padx=25)
sliderO = CTkSlider(master=frameE, from_=0, to=50, number_of_steps=50, command=getO)
sliderO.pack(anchor="center", padx=25, pady=(5,5))
sliderO.set(0)

labelO2 = CTkLabel(master=frameE, text="Spawn 0 O₂", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
labelO2.pack(anchor="w", pady=(25,5), padx=25)
sliderO2 = CTkSlider(master=frameE, from_=0, to=50, number_of_steps=50, command=getO2)
sliderO2.pack(anchor="center", padx=25, pady=(5,5))
sliderO2.set(0)

CTkButton(master=frameE,  text="Run", command=run).place(relx=0.5, rely=0.95, anchor="center")

frameW = CTkFrame(master=app, width=300, height=700, fg_color="#ffffff", corner_radius=25, bg_color='#000002')
pywinstyles.set_opacity(frameW, color="#000002")
frameW.grid(row=0, column=0, padx=(50,0), pady=50, sticky="nswe")

reactionNO_title = CTkLabel(master=frameW, text="NO Reaction Mechanism:", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
reactionNO_title.pack(anchor="w", padx=25, pady=(50,15))
reactionNO_mechanism = CTkLabel(master=frameW, text="NO + O₃ → NO₂ + O₂ \nNO₂ + O → NO + O₂", text_color="black", anchor="w", justify="left", font=("Arial Italic", 24))
reactionNO_mechanism.pack(anchor="w", padx=25, pady=10)

lineNO = CTkProgressBar(master=frameW, width=250, height=5, fg_color="black", progress_color="black")
lineNO.pack(anchor="w", padx=25, pady=10)

reactionNO_overall = CTkLabel(master=frameW, text="O₃ + O → 2O₂", text_color="black", anchor="w", justify="left", font=("Arial Italic", 24))
reactionNO_overall.pack(anchor="w", padx=25, pady=10)

reactionCl_title = CTkLabel(master=frameW, text="Cl Reaction Mechanism:", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
reactionCl_title.pack(anchor="w", padx=25, pady=(50,15))
reactionCl_mechanism = CTkLabel(master=frameW, text="Cl + O₃ → ClO + O₂ \nClO + O → Cl + O₂", text_color="black", anchor="w", justify="left", font=("Arial Italic", 24))
reactionCl_mechanism.pack(anchor="w", padx=25, pady=10)

lineCl = CTkProgressBar(master=frameW, width=250, height=5, fg_color="black", progress_color="black")
lineCl.pack(anchor="w", padx=25, pady=10)

reactionCl_overall = CTkLabel(master=frameW, text="O₃ + O → 2O₂", text_color="black", anchor="w", justify="left", font=("Arial Italic", 24))
reactionCl_overall.pack(anchor="w", padx=25, pady=10)


app.bind("<Configure>", bg_resizer)
app.mainloop()