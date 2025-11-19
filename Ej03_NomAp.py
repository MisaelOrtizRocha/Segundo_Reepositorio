import tkinter as  tk

ventana = tk.Tk ()
ventana.title( "Ej. 1 Misa" )
ventana.geometry ("400x270")

etiqueta = tk.Label (ventana, text= "Nombre y apellido", font=("Arial", 16))
etiqueta.pack (pady=10)

entrada1 = tk.Entry (ventana, font = ("Arial", 12))
entrada1.pack (pady=20)

entrada2 = tk.Entry (ventana, font = ("Arial", 12))
entrada2.pack (pady=10)

def mostrar_texto():
   nombre=entrada1.get()
   apellido=entrada2.get()
   etiqueta.config(text=f" {nombre}{apellido}")
  
boton = tk.Button(ventana, text="Mostrar texto", command=mostrar_texto)
boton.pack(pady=10)

etiqueta = tk.Label(ventana, text="", font=("Arial", 12), fg="blue")
etiqueta.pack(pady=5)



ventana.mainloop()