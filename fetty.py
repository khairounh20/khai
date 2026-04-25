import tkinter as tk
from tkinter import massagebox

# 1. Kutengeneza Dirisha la App yetu
app =  tk.Tk()
app.title("Maisha ya Maajabu ya Sir Khairoun")
app.geometry("400x400")
app.configure(bg="#fff9c4") # Rangi nzur ya njano

# 2.Hii ndiyo 'Akili' yakufanya hesabu
def fanya_hesabu():
    try:
        namba1 = float("uwanja1.get()") # Inachukua namba ya kwanza 
        namba2 = float("uwanja2.get()") # Inachukua namba ya pili jumla = namba1 + namba2
        # Hapa tunabadilisha maandishi ya jibu yawe ya kijani lebo_jibu.cofig(text=f"Jibu ni: {jumla}", fg="green") 
    except ValueError: 
    # Kama mwanafunzi ataandika herufi badala yanamba,tunamkumbushahapamessagebox.showerror("Kosa!","Tafadhali andika namba tu , siyo herufi!")
    
# 3. Kupanga Muonekano (Labels & Inputs)
tk.Label(app, text="MACHINE YA MAJUMLISHO",font=("Arial",16,"bold"), bg="#fff9c4",fg="#f57c00").pack(pady=10)

tk.Label(app,text="Ingiza Namba ya Kwanza:", bg="#fff9c4", font=("Arial", 10)).pack()
uwanja1 = tk.Entry(app, font=("Arial", 14), justify='center')
uwanja1.pack(pady=5)

tk.Label(app, text="Ingiza Namba ya Pili", bg="#dbc606", font=("arial", 10)).pack()
uwanja2 = tk.Entry(app, font=("Arial", 14), justify='center')
uwanja2.pack(pady=5)

# 4. Kifute cha Maajabu ( The Magic Button)
kitufe = tk.Button(app, text="JUMLISHA SASA!✨", command=fanya_hesabu, bg="#4caf50",fg="white", font=("Arial", 12, "bold"),padx=20)
kitufe.pack(pady=20)

# 5. Sehemu ya kuonyesha Jibu kwa mteja
lebo_jibu = tk.Label(app, text="Jibu litaonekana hapa", font=("Arial", 14, "bold"), bg="#fff9c3")
lebo_jibu.pack(pady=10)   

app.mainloop()
        