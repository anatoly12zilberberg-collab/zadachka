import copy
import random
import tkinter as tk
import random as rd
root = tk.Tk()
root.geometry("500x500")

buttons = [] #список кнопок
koordinati=[]


for l in range(10):
    for c in range(10):
        koordinati.append([l,c])
mina=[]
mins=35
for l in range(10):
    for c in range(10):
        koordinati.append([l,c])
gdemina=[[0 for i in range(10)]for j in range(10)]

while mins!=0:
    a = copy.deepcopy(rd.choice(koordinati))
    koordinati.remove(a)
    mina.append(a)
    gdemina[a[0]][a[1]]=9
    mins -= 1
for l in range(10):
    print(gdemina[l])
print("ㅤㅤㅤㅤㅤㅤ ㅤㅤㅤㅤㅤ")
for i in range(len(gdemina)):
    for j in range(len(gdemina)):
        if [i,j] in mina:
            for m in range(-1, 2):
                for z in range(-1, 2):
                    if len(gdemina) > i + m >= 0 and len(gdemina) > j + z >= 0:
                        if gdemina[i+m][j+z]!=9:
                            gdemina[i+m][j+z]+=1


for l in range(10):
    print(gdemina[l])

def LKM(a,b):
    n=0
    if buttons[a][b].cget("text") == "ㅤ":
        open(a,b)
    elif buttons[a][b].cget("text") != "flag":
        for c in range(-1, 2):
            for v in range(-1, 2):
                if 0 <= a+c < len(gdemina):
                    if 0 <= b+v < len(gdemina):
                        if buttons[a + c][b + v].cget("text") == "flag":
                            n+=1
        if n == int(buttons[a][b].cget("text")):
            for e in range(-1, 2):
                for r in range(-1, 2):
                    if 0 <= a+e < len(gdemina):
                        if 0 <= b+r < len(gdemina):
                            if buttons[a+e][b+r].cget("text") == "ㅤ":
                                if buttons[a + e][b + r].cget("text") != "flag":
                                    buttons[a+e][b+r].config(text=gdemina[a+e][b+r])
                                    if gdemina[a+e][b+r]==9:
                                        exit()
def open(a,b):
    if buttons[a][b].cget("text") == "ㅤ":
        buttons[a][b].config(text=gdemina[a][b])
        if gdemina[a][b] > 0:
            print(gdemina[a][b])
            if gdemina[a][b] == 9:
                exit()
        if gdemina[a][b]==0:
            for t in range(-1, 2):
                for y in range(-1, 2):
                    if 0 <= a + t < len(gdemina):
                        if 0 <= b + y < len(gdemina):
                            open(a + t,b + y)



def PKM(e,a,b):
    print("PKM")
    if buttons[a][b].cget("text")=="ㅤ":
        buttons[a][b].configure(text="flag")
    elif buttons[a][b].cget("text")=="flag":
        buttons[a][b].configure(text = "ㅤ")




for j in range(10):
    buttons.append([])
    for h in range(10):
        root.grid_rowconfigure(h, weight=1)
        root.grid_columnconfigure(h, weight=1)
        f = tk.Button(root, text="ㅤ", width=5, height=1,command=lambda a=j, b = h: LKM(a,b))
        f.bind("<Button-3>", lambda e, a=j, b = h: PKM(e,a,b))
        buttons[j].append(f)
        f.grid(row=j, column=h)
print(1)
print(2)
print(3)


root.mainloop()