import tkinter as tk
from tkinter import Toplevel

ventana_p = tk.Tk()
ventana_p.title("Ventana Principal")
ventana_p.geometry("400x250")

def abrir_ventana_hija():
    ventana_hija = Toplevel(ventana_p)
    ventana_hija.title("Ventana Hija")
    ventana_hija.geometry("250x150")

    etiqueta = tk.Label(ventana_hija, text="Misael Ortiz Rocha", font=("Arial", 12))
    etiqueta.pack(pady=25)
    
def abrir_ventana_Men():
    ventana_mensaje = Toplevel(ventana_p)
    ventana_mensaje.title("Ventana Hija")
    ventana_mensaje.geometry("250x150")
    
    etiqueta = tk.Label(ventana_mensaje, text="Programado con Python", font=("Arial", 12))
    etiqueta.pack(pady=25)
    
boton_abrir = tk.Button(ventana_p, text="Abrir Ventana Nombre", command=abrir_ventana_hija)
boton_abrir.pack(pady=30)

boton_abrir = tk.Button(ventana_p, text="Abrir Ventana mensaje", command=abrir_ventana_Men)
boton_abrir.pack(pady=60)

ventana_p.mainloop()