# CBTIS 89
# Programacion 3-B T.M
# Misael Ortiz Rocha

import tkinter as tk

Ventana_p = tk.Tk()
Ventana_p.title ("Misael Ortiz Rocha")
Ventana_p.geometry("500x650")

eti_nom = tk.Label(Ventana_p,text="Nombre del cliente: ",font=("Impact",12))
eti_nom.pack(pady=5)
entrada_nom = tk.Entry(Ventana_p, font=("Arial",12))
entrada_nom.pack(pady=5)

eti_pr= tk.Label(Ventana_p,text="Precio por llanta: ",font=("Impact",12))
eti_pr.pack(pady=5)
entrada_pr = tk.Entry(Ventana_p, font=("Arial",12))
entrada_pr.pack(pady=5)

eti_can = tk.Label(Ventana_p,text="Cantidad de llantas: ",font=("Impact",12))
eti_can.pack(pady=5)
entrada_can = tk.Entry(Ventana_p, font=("Arial",12))
entrada_can.pack(pady=5)

eti_edad = tk.Label(Ventana_p,text="Edad del cliente: ",font=("Impact",12))
eti_edad.pack(pady=5)
entrada_edad = tk.Entry(Ventana_p, font=("Arial",12))
entrada_edad.pack(pady=5)

seleccion = tk.IntVar()
    
opcion = seleccion.get()
def Total ():
    
    try:
        nom  = (entrada_nom.get())
        eti_cliente.config(text=f"Cliente: {nom}")
    except:
        eti_cliente.config(text="Introduce un caracter valido")
    try:
        num1 = float(entrada_pr.get())
        num2 = float(entrada_can.get())
        SubT = (num2*num1)
        eti_subtT.config(text=f"Subt = : {SubT}$")
    except:
        eti_subtT.config(text="Introduce un caracter valido")
        
    try:
        num1 = float(entrada_pr.get())
        num2 = float(entrada_can.get())
        IVA = (num1*num2*0.16)
        eti_IVA.config(text=f"IVA = {IVA}$")
    except ValueError:
        eti_IVA.config(text="Introduce un caracter valido") 
    try:
        num1 = float(entrada_pr.get())
        num2 = float(entrada_can.get())
        precio = (num1*num2)
    except ValueError:
        eti_desc.config(text="Por favor, ingresa un número válido.")
        return
    if opcion == 1:
        descuento = precio * 0.00
        eti_desc.config(text=f"Descuento aplicado (0%): ${descuento:.2f}")
    elif opcion == 2: 
        descuento = precio * 0.10
        eti_desc.config(text=f"Descuento aplicado (10%): ${descuento:.2f}")
    elif opcion == 2: 
        descuento = precio * 0.20
        eti_desc.config(text=f"Descuento aplicado (20%): ${descuento:.2f}")
    else:
        eti_desc.config(text="Seleccione una opción de descuento.")
    try:
        edad = float(entrada_edad.get())
        num = float(entrada_pr.get())
    except ValueError:
        eti_desc.config(text="Por favor, ingresa un número válido.")
        return
    if edad>= 50 and edad<60:
        incentivo = (num/2)
        eti_desc.config(text=f"Incentivo por edad: ${incentivo:.2f}")
    elif edad>= 60:
        incentivo = (num)
        eti_desc.config(text=f"Incentivo por edad: ${incentivo:.2f}")
        
    try: 
        
        Tot = (SubT+IVA-incentivo)
        eti_TOT.config(text=f"Total a pagar: ${Tot:.2f}") 
    except ValueError:
        eti_TOT.config(text="Por favor, ingresa un número válido.")
        
radio1 = tk.Radiobutton(Ventana_p, text="Descuento del 0%", variable=seleccion, value=1)
radio2 = tk.Radiobutton(Ventana_p, text="Descuento del 10%", variable=seleccion, value=2)
radio3 = tk.Radiobutton(Ventana_p, text="Descuento del 20%", variable=seleccion, value=3)

radio1.pack(pady=5)
radio2.pack(pady=5)
radio3.pack(pady=5)
    
btn_Calcular = tk.Button(Ventana_p,text="Calcular total a pagar", font=("Arial", 12), command=Total)
btn_Calcular.pack(pady=10)

eti_cliente = tk.Label(text="")
eti_cliente.pack(pady=5)

eti_subtT= tk.Label(text="")
eti_subtT.pack(pady=5)

eti_IVA= tk.Label(text="")
eti_IVA.pack(pady=5)

eti_desc= tk.Label(text="")
eti_desc.pack(pady=5)

eti_incentivo= tk.Label(text="")
eti_incentivo.pack(pady=5)

eti_TOT= tk.Label(text="")
eti_TOT.pack(pady=5)
 
Ventana_p.mainloop()