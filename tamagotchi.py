from random import randrange  #im using this tamagothc itutorial and they tell us to improt this, nto sure what its used fo ryet.1
import tkinter as tk
import time
import textwrap
import sys
from pathlib import Path
from tkextrafont import Font


class asciicada:

    def __init__(self):
        self.name="baker"
        self.hunger = 50
        self.happy=50
        self.nrg = 50
        self.blinking = False
        self.cooldwon=False

    def cooling(self):
        self.cooldwon=True
        app.after(10000, self.coolingrestart)
    def coolingrestart(self):
        self.cooldwon=False


    def cicadacli(self):
      with open("assetsicada/cicada_normal.txt", "r", encoding="utf-8") as file:
        art = file.read()
        print(art)

    def cicadablinksocute(self):
        with open("assetsicada/cicada_blink.txt", "r", encoding = 'utf-8') as blinky:
            blink1 = blinky.read()
            lines = blink1.splitlines()
            padding = (65 - max(len(line) for line in lines)) // 2
            return "\n".join(" " * padding + line for line in lines)

    def cicadagui(self):
        with open("assetsicada/cicada_normal.txt", "r", encoding = "utf-8") as normal:
            normal1 = normal.read()     
            #the next 3 lines needed to be ai generated, its to help with centering, i had no clue why it wouldnt center :/
            lines = normal1.splitlines()
            padding = (65 - max(len(line) for line in lines)) // 2
            return "\n".join(" " * padding + line for line in lines)

    def cicadahappy(self):
        with open("assetsicada/cicada_happylove.txt","r", encoding="utf-8") as hearts:
            happy1 = hearts.read()
            lines = happy1.splitlines()
            padding = (65 - max(len(line) for line in open("assetsicada/cicada_normal.txt", encoding="utf-8").read().splitlines())) // 2
            return "\n".join(" " * padding+ line for line in lines)

            
    def feed(self):
        self.hunger = max(0, self.hunger - 10)


    def pet(self):
        self.happy = min(100, self.happy + 10)

    def run(self):
        self.cicadacli()
        while True:
            print("1, feed")
            print("2, play")
            print("3, status")
            print("4, quit")
            choice = input("")

            if choice == "1":
                self.feed()
                print("fed successful") 
                if self.hunger == 0:
                    print("you killed baker, you monster")
                print(self.hunger)
            elif choice == "2":
                print( "play successful")
            elif choice == "3":
                print(f"your pets name is {self.name}")
            elif choice == "4":
                break
            else:
                print("invaild")


    def blink(self):
        if self.blinking:
            return
        cicada.configure(state='normal')
        cicada.delete("1.0", "end")
        cicada.insert("1.0", self.cicadablinksocute())
        cicada.configure(state = 'disabled')
        app.after(700, self.normal)

    def normal(self):
        if self.blinking:
            return
        cicada.configure(state = 'normal')
        cicada.delete("1.0", "end")
        cicada.insert("1.0", self.cicadagui())
        cicada.configure(state='disabled')
        app.after(1000, self.blink)

    def happyscicada(self):
        self.blinking=True
        cicada.configure(state='normal')
        cicada.delete("1.0","end")
        cicada.insert("1.0",self.cicadahappy())
        cicada.configure(state='disabled')
        app.after(3000,self.blinkingfalse)

    def blinkingfalse(self):
        self.blinking=False
        self.normal()

    def pets(self):  #button handler, while pet is the game mechanic
        if not self.cooldwon:
            self.pet()
            self.happyscicada()
            self.cooling()
guigui = asciicada()

#ui  stuff now

app = tk.Tk()
app.title('you and the cicada. the cicada and you')
app.geometry('600x500')
app.resizable(False, False)
app.configure(bg="#CDDACC")
border = tk.Frame(app,bg="#0F380F", padx=3,pady=3) 
cicada = tk.Text(border, font=("Lucida Console", 9), bg = "#B6CFB9", fg='#0F380F', relief='flat', borderwidth=0,wrap='none', width=65, height=27, padx=0, pady=0) 
cicada.pack()
border.place(relx=0.5, y=10, anchor="n")
cicada.insert("1.0", guigui.cicadagui())
cicada.configure(state='disabled')
pets=tk.Button(app,text="pet him.", command=guigui.pets,bg="#B6CFB9",fg="#0F380F", font=("Lucida Console", 15))
pets.place(relx=0.2,y=420,anchor="center")

app.after(500, guigui.blink) #blinking start!
app.mainloop()  