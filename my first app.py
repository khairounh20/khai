import tkinter as tk
from tkinter import messagebox

# 1. Kutengeneza Dirisha Kuu
window = tk.Tk()
window.title("Likindy junior App")
window.geometry("400x300") # Upana na urefu waa dirisha
window.configure(bg="#1dd563") # Rangi ya background 

# 2. Function ya nini kitatokea kikibonyezwa
def bonyeza_hapa():
    jina = uwanja_wa_jina.get()
    if jina:
        messagebox.showinfo("Salamu", f"Hongera {jina}!\nUmefanikiwakufungua Window  yako ya kwanza!")
    else:
        messagebox.showwarning("Onyo", "Tafadhali andika jina lako kwanza!")
                               
# 3. Maandishi (Label)
lebo = tk.Label(window, text ="Karibu kwenye python GUI!", font=("Arial", 14, "bold"), bg="#5ff6e2")  
lebo.pack(pady=20)

# 4. Sehemu ya kuandika (Entry)
uwanja_wa_jina = tk.Entry(window, font=("Arial", 12))
uwanja_wa_jina.pack(pady=10)

# 5. Kitufe (Button)
kitufe =tk.Button(window, text="NIBONYEZE", command=bonyeza_hapa, bg="#2196f3", fg="White",font=("Arial", 10, "bold"))
kitufe.pack(pady=20)

# 6. Kuwasha Dirisha
window.mainloop()
                                 

        