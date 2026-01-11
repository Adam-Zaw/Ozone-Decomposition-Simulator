
from customtkinter import *

NO = 0
O3 = 0
NO2 = 0
O2 = 0
O = 0

def getNO(value):
    global NO
    NO = int(value)
    labelNO.configure(text=f"Spawn {int(value)} NO")

def getO3(value):
    global O3
    O3 = int(value)
    labelO3.configure(text=f"Spawn {int(value)} O3")

def getNO2(value):
    global NO2
    NO2 = int(value)
    labelNO2.configure(text=f"Spawn {int(value)} NO2")

def getO2(value):
    global O2
    O2 = int(value)
    labelO2.configure(text=f"Spawn {int(value)} O2")

def getO(value):
    global O
    O = int(value)
    labelO.configure(text=f"Spawn {int(value)} O")

app = CTk()
app.geometry("1100x800")

frameE = CTkFrame(master=app, width=300, height=800, fg_color="#ffffff")
frameE.pack_propagate(0)
frameE.pack(expand=True, anchor="e")

labelNO = CTkLabel(master=frameE, text="Spawn 0 NO", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
labelNO.pack(anchor="w", pady=(50,5), padx=50)
sliderNO = CTkSlider(master=frameE, from_=0, to=50, number_of_steps=50, command=getNO)
sliderNO.pack(anchor="center", pady=(5,25))
sliderNO.set(0)

labelO3 = CTkLabel(master=frameE, text="Spawn 0 O3", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
labelO3.pack(anchor="w", pady=(25,5), padx=50)
sliderO3 = CTkSlider(master=frameE, from_=0, to=50, number_of_steps=50, command=getO3)
sliderO3.pack(anchor="center", pady=(5,25))
sliderO3.set(0)

labelNO2 = CTkLabel(master=frameE, text="Spawn 0 NO2", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
labelNO2.pack(anchor="w", pady=(25,5), padx=50)
sliderNO2 = CTkSlider(master=frameE, from_=0, to=50, number_of_steps=50, command=getNO2)
sliderNO2.pack(anchor="center", pady=(5,25))
sliderNO2.set(0)

labelO2 = CTkLabel(master=frameE, text="Spawn 0 O2", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
labelO2.pack(anchor="w", pady=(25,5), padx=50)
sliderO2 = CTkSlider(master=frameE, from_=0, to=50, number_of_steps=50, command=getO2)
sliderO2.pack(anchor="center", pady=(5,25))
sliderO2.set(0)

labelO = CTkLabel(master=frameE, text="Spawn 0 O", text_color="black", anchor="w", justify="left", font=("Arial Bold", 24))
labelO.pack(anchor="w", pady=(25,5), padx=50)
sliderO = CTkSlider(master=frameE, from_=0, to=50, number_of_steps=50, command=getO)
sliderO.pack(anchor="center", pady=(5,25))
sliderO.set(0)

CTkButton(master=frameE,  text="Run").place(relx=0.5, rely=0.9, anchor="center")

app.mainloop()