import tkinter as tk
import random
slop = False
ter = False
firefo = False
tictactow = False
tictactow_score = 0
class tictac:
    def __init__(self, master):
        self.sz = 0         #0=nic, 1= X, 2= O
        self.sm = 0
        self.sv = 0
        self.mz = 0
        self.mm = 0
        self.mv = 0
        self.jz = 0
        self.jm = 0
        self.jv = 0
        self.textsz = ""
        self.textsm = ""
        self.textsv = ""
        self.textmz = ""
        self.textmm = ""
        self.textmv = ""
        self.textjz = ""
        self.textjm = ""
        self.textjv = ""
        self.taktik = False
        self.postup = False
        self.postup_pole = ""
        self.hrac = False

        self.window = tk.Toplevel(master)
        self.window.title("Tic Tac Toe")
        self.window.geometry("400x400")
        self.window.protocol("WM_DELETE_WINDOW", self.on_close)
        self.nadpis = tk.Label(self.window, text="Piškvorky", font=("arial", 30))
        self.score = tk.Label(self.window, text=f"Skóre: {tictactow_score}", font=("arial", 20))
        self.nadpis.pack(pady=10)
        self.score.pack(pady=5)
        self.frame = tk.Frame(self.window)
        self.frame.pack(expand=True, fill="both")
        self.frame.columnconfigure(0, weight=1)
        self.frame.rowconfigure(0, weight=1)
        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(1, weight=1)
        self.frame.columnconfigure(2, weight=1)
        self.frame.rowconfigure(2, weight=1)
        self.btnsz = tk.Button(self.frame, textvariable=self.textsz, font= ("arial", 40), command=lambda: self.tah("sz"))
        self.btnsz.grid(row=0, column=0, sticky="nsew")
        self.btnsm = tk.Button(self.frame, textvariable=self.textsm, font= ("arial", 40), command=lambda: self.tah("sm"))
        self.btnsm.grid(row=0, column=1, sticky="nsew")
        self.btnsv = tk.Button(self.frame, textvariable=self.textsv, font= ("arial", 40), command=lambda: self.tah("sv"))
        self.btnsv.grid(row=0, column=2, sticky="nsew")                     #prvni rada
        self.btnmz = tk.Button(self.frame, textvariable=self.textmz, font= ("arial", 40), command=lambda: self.tah("mz"))
        self.btnmz.grid(row=1, column=0, sticky="nsew")
        self.btnmm = tk.Button(self.frame, textvariable=self.textmm, font= ("arial", 40), command=lambda: self.tah("mm"))
        self.btnmm.grid(row=1, column=1, sticky="nsew")
        self.btnmv = tk.Button(self.frame, textvariable=self.textmv, font= ("arial", 40), command=lambda: self.tah("mv"))
        self.btnmv.grid(row=1, column=2, sticky="nsew")            #druha rada  
        self.btnjz = tk.Button(self.frame, textvariable=self.textjz, font= ("arial", 40), command=lambda: self.tah("jz"))
        self.btnjz.grid(row=2, column=0, sticky="nsew")
        self.btnjm = tk.Button(self.frame, textvariable=self.textjm, font= ("arial", 40), command=lambda: self.tah("jm"))
        self.btnjm.grid(row=2, column=1, sticky="nsew")
        self.btnjv = tk.Button(self.frame, textvariable=self.textjv, font= ("arial", 40), command=lambda: self.tah("jv"))
        self.btnjv.grid(row=2, column=2, sticky="nsew")            #treti rada
        self.frame.winfo_geometry()
    def tah(self, pozice):
        if getattr(self, pozice) == 0:
            setattr(self, pozice, 1)
            setattr(self, f"text{pozice}", "X")
            getattr(self, f"btn{pozice}").config(text=getattr(self, f"text{pozice}"))
            self.hrac = True
            self.checkwin()
    def checkwin(self):
        global tictactow_score
        if self.sz == 1 and self.sm == 1 and self.sv == 1 or self.mz == 1 and self.mm == 1 and self.mv == 1 or self.jz == 1 and self.jm == 1 and self.jv == 1 or self.sz == 1 and self.mz == 1 and self.jz == 1 or self.sm == 1 and self.mm == 1 and self.jm == 1 or self.sv == 1 and self.mv == 1 and self.jv == 1 or self.sz == 1 and self.mm == 1 and self.jv == 1 or self.sv == 1 and self.mm == 1 and self.jz == 1:
            tictactow_score += 1
            self.score.config(text=f"Skóre: {tictactow_score}")
            print("Vyhrál jsi!")
            print(self.sz, self.sm, self.sv, self.mz, self.mm, self.mv, self.jz, self.jm, self.jv)
            self.reset()
        elif self.sz == 2 and self.sm == 2 and self.sv == 2 or self.mz == 2 and self.mm == 2 and self.mv == 2 or self.jz == 2 and self.jm == 2 and self.jv == 2 or self.sz == 2 and self.mz == 2 and self.jz == 2 or self.sm == 2 and self.mm == 2 and self.jm == 2 or self.sv == 2 and self.mv == 2 and self.jv == 2 or self.sz == 2 and self.mm == 2 and self.jv == 2 or self.sv == 2 and self.mm == 2 and self.jz == 2:
             print("Prohrál jsi!")
             print(self.sz, self.sm, self.sv, self.mz, self.mm, self.mv, self.jz, self.jm, self.jv)
             self.reset()

        else:
            if (self.sz !=0 and self.sm !=0 and self.sv !=0 and self.mz !=0 and self.mm !=0 and self.mv !=0 and self.jz !=0 and self.jm !=0 and self.jv !=0):
                self.score.config(text=f"Skóre: {tictactow_score}")
                print("Remíza!")
                print(self.sz, self.sm, self.sv, self.mz, self.mm, self.mv, self.jz, self.jm, self.jv)
                self.reset()
            else:
                if self.hrac == True:
                    self.hrac = False
                    self.pocitac()
    def reset(self):
        self.sz = 0
        self.sm = 0
        self.sv = 0
        self.mz = 0
        self.mm = 0
        self.mv = 0
        self.jz = 0
        self.jm = 0
        self.jv = 0
        self.textsz = ""
        self.textsm = ""
        self.textsv = ""
        self.textmz = ""
        self.textmm = ""
        self.textmv = ""
        self.textjz = ""
        self.textjm = ""
        self.textjv = ""
        self.btnsz.config(text=self.textsz)
        self.btnsm.config(text=self.textsm)
        self.btnsv.config(text=self.textsv)
        self.btnmz.config(text=self.textmz)
        self.btnmm.config(text=self.textmm)
        self.btnmv.config(text=self.textmv)
        self.btnjz.config(text=self.textjz)
        self.btnjm.config(text=self.textjm)
        self.btnjv.config(text=self.textjv)
        self.taktik = False
        self.postup = False
        self.hrac = False
    def pocitac(self):
        global sz
        global sm
        global sv
        global mz
        global mm
        global mv
        global jz
        global jm
        global jv
        if self.sz == 1 or self.sv == 1 or self.jz == 1 or self.jv == 1:
            if self.postup == True:
                if self.postup_pole == "sm":
                    if self.jm == 0:
                        self.jm = 2
                        self.textjm = "O"
                        self.btnjm.config(text=self.textjm)
                        self.checkwin()
                else:
                    self.typy()
                if self.postup_pole == "mz":
                    if self.mv == 0:
                        self.mv = 2
                        self.textmv = "O"
                        self.btnmv.config(text=self.textmv)
                        self.checkwin()
                    else:
                        self.typy()
                if self.postup_pole == "mv":
                    if self.mz == 0:
                        self.mz = 2
                        self.textmz = "O"
                        self.btnmz.config(text=self.textmz)
                        self.checkwin()
                    else:
                        self.typy()
                if self.postup_pole == "jm":
                    if self.sm == 0:
                        self.sm = 2
                        self.textsm = "O"
                        self.btnsm.config(text=self.textsm)
                        self.checkwin()
                    else:
                        self.typy()
                    self.typy()
            if self.taktik == True:
                if self.mm == 0:
                    self.mm = 2
                    self.textmm = "O"
                    self.btnmm.config(text=self.textmm)
                    self.postup = True
                    self.checkwin()
                else:
                    self.typy()     
            if self.taktik == False:
                self.taktik = True
                self.moznosti_counter()

        else:
            self.typy()
        
    def moznosti_counter(self):
        pick = random.choice(["sm","mz","mv","jm",])
        if getattr(self, pick) == 0:
            setattr(self, pick, 2)
            setattr(self, f"text{pick}", "O")
            getattr(self, f"btn{pick}").config(text=getattr(self, f"text{pick}"))
            self.postup_pole = pick
            self.checkwin()
        else:
            self.moznosti_counter()
    def typy(self):
        global sz
        global sm
        global sv
        global mz
        global mm
        global mv
        global jz
        global jm
        global jv
        self.pokus = random.choice(["sz","sm","sv","mz","mm","mv","jz","jm","jv"])
        if getattr(self, self.pokus) == 0:
            setattr(self, self.pokus, 2)
            setattr(self, f"text{self.pokus}", "O")
            getattr(self, f"btn{self.pokus}").config(text=getattr(self, f"text{self.pokus}"))
            self.checkwin()
        else:
            self.typy()
    def on_close(self):
        global tictactow
        tictactow = False
        self.window.destroy()
class SlopyfiWindow:
    def __init__(self, master):
        self.window = tk.Toplevel(master)
        self.window.title("Slopyfi Player")
        self.window.geometry("1300x900")
        self.window.configure(bg="lightblue")
        self.nadpis = tk.Label(self.window, text="  Vítejte v Slopyfi Playeru   ", bg="lightblue", fg="white", font=("arial", 30))
        self.nadpis.pack(pady=20)
        self.window.protocol("WM_DELETE_WINDOW",self.on_close)
    def on_close(self):
        global slop
        slop = False
        self.window.destroy()

class Terminal:
    def __init__(self, master):
        self.window = tk.Toplevel(master)
        self.window.title("Terminal")
        self.window.geometry("1300x900")
        self.window.configure(bg="Black")
        
        self.label = tk.Label(self.window, text="Vítejte v Terminalu", bg="Black", fg="white")
        self.label.pack(pady=20)
        self.window.protocol("WM_DELETE_WINDOW",self.on_close)
    def on_close(self):
        global ter
        ter = False
        self.window.destroy()
class Firefox:
    def __init__(self, master):
        self.window = tk.Toplevel(master)
        self.window.title("Firefox")
        self.window.geometry("1300x900")
        self.window.configure(bg="grey")
        self.error = tk.Label(self.window, text="Chyba v připojení k internetu asi ti někdo vypojil ethernet", bg="grey", fg="white", font=("arial", 30))
        self.error.pack(pady=150)
        self.reload = tk.Label(self.window, text="Zkusit znovu", bg="#2750F5", fg="white", font=("arial", 20))
        self.reload.pack(pady=20, anchor="s")
        self.reload.bind("<Button-1>", self.pokus)
        self.window.protocol("WM_DELETE_WINDOW",self.on_close)
    def on_close(self):
        global firefo
        firefo = False
        self.window.destroy()
    def pokus(self, event):
        self.error2 = tk.Label(self.window, text="(nebo jsem byl moc línej naproramovat funkční prohlížeč)", bg="grey", fg="white", font=("arial", 15))
        self.error2.pack(pady=20)

class MojeAplikace:
    def __init__(self, master):
        self.master = master  #master=root
        self.master.title("Lachnux")
        self.master.geometry("1300x900")
        self.master.configure(bg="black")
        self.boottxt = [
            "Lachnux OS se spouští...[✓]",
            "Kontrola hardwaru...[✓]",
            "Inicializace systému...[✓]",
            "Spouštění služeb...[✓]",
            "si myslis ze budu neco vymyslet..[x]",
            "už jen chvile...[x]",
            "Jdou dva a prostřední upadl..[✓]",
            "kamo kdo si to cte..[✓]",
            "máš hodně volnyho casu...[✓]",
            "už bude konec...[x]",
            "dej dobrý hodnocení...[✓]",
            "za chvili..[✓]",
            "už to je ...[✓]",
            "Lachnux OS je připraven!"
        ]
        self.textindex = 13 # debug kdyz ne tak 0
        self.boot = tk.Label(self.master, text=self.boottxt[self.textindex], bg="black", fg="white", font=("arial", 10),anchor="w", justify="left")
        self.boot.pack(pady=5, padx=5, anchor="nw")
        self.boting()
    def boting(self):
        if self.textindex < 13:
            self.textindex += 1
            stary_text = self.boot.cget("text")
            novy_text = stary_text + "\n" + self.boottxt[self.textindex]
            self.boot.config(text=novy_text)
            self.master.after(1000, self.boting)
            
        else:
            self.boot.destroy()
            self.icons()        
    def icons(self):
        self.master.configure(bg="lightblue")
        try:
            self.terminalimg = tk.PhotoImage(file="os-skola/terminal.png")
            self.terminalimg = self.terminalimg.subsample(10, 10)
            self.terminal = tk.Label(self.master, image=self.terminalimg, bg="lightblue")
            self.terminal.place(x=0, y=0)
            self.terminal.bind("<Button-1>", self.otevri_terminal)
        except Exception as e:
            print(f"Chyba při načítání terminal.png: {e}")
        try:
            self.slopeimg = tk.PhotoImage(file="os-skola/slopyfi.png")
            self.slopeimg = self.slopeimg.subsample(11, 11)
            self.slopyfi_icon = tk.Label(self.master, image=self.slopeimg, bg="lightblue")
            self.slopyfi_icon.place(x=0, y=100)
            self.slopyfi_icon.bind("<Button-1>", self.otevri_slopyfi)
        except Exception as e:
            print(f"Chyba při načítání slopyfi.png: {e}")
        try:
            self.fireimg = tk.PhotoImage(file="os-skola/firefox.png")
            self.fireimg = self.fireimg.subsample(14, 14)
            self.firefox = tk.Label(self.master, image=self.fireimg, bg="lightblue")
            self.firefox.place(x=0, y=200)
            self.firefox.bind("<Button-1>", self.open_fire)
        except Exception as e:
            print(f"Chyba při načítání firefox.png: {e}")
        try:
            self.ticimg = tk.PhotoImage(file="os-skola/tic.png")
            self.ticimg = self.ticimg.subsample(6, 6)
            self.tic = tk.Label(self.master, image=self.ticimg, bg="lightblue")
            self.tic.place(x=0, y=300)
            self.tic.bind("<Button-1>", self.otevri_tic)
        except Exception as e:
            print(f"Chyba při načítání tic.png: {e}")
    def open_fire(self, event):
        global firefo
        if firefo == False:
            firefo = True
            self.app_firefox = Firefox(self.master)
    def otevri_slopyfi(self, event):
        global slop
        if slop == False:
            slop = True
            self.app_slopyfi = SlopyfiWindow(self.master)

    def otevri_terminal(self, event):
        global ter
        if ter == False:
            ter = True
            self.app_terminal = Terminal(self.master)
    def otevri_tic(self, event):
        global tictactow
        if tictactow == False:
            tictactow = True
            self.app_tic = tictac(self.master)
if __name__ == "__main__":
    root_okno = tk.Tk()
    app = MojeAplikace(root_okno)
    root_okno.mainloop() 
