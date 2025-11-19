import tkinter as tk
from tkinter import ttk
from tkinter import font

ventana_p = tk.Tk()
ventana_p.title("ComboBox")
ventana_p.geometry("300x200")
ventana_p.configure(bg="#d3ffff")

fuente = font.Font(family="Impact", size=16)

etiqueta = tk.Label(ventana_p, text="Selecciona una carrera", font=fuente)
etiqueta.pack(pady=5)

opciones = ["Programacion","ARH", "Arquitectura", "E-Comerce", "Comercio Internacional", "Construccion", "Contabilidad", "Mecatronica"]
ComboColores = ttk.Combobox(ventana_p, values=opciones, state="readonly")
ComboColores.pack(pady=10)

def mostrar_sele(evento):
    seleccion = ComboColores.get()
    etiqueta_resul.config(text=f"Seleccionaste: {seleccion}")

ComboColores.bind("<<ComboboxSelected>>", mostrar_sele)

etiqueta_resul = tk.Label(ventana_p, text="")
etiqueta_resul.pack(pady=10)

ventana_p.mainloop()