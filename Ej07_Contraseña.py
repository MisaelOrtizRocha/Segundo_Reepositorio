import tkinter as tk
from tkinter import messagebox
from tkinter import font


# Función para verificar la contraseña
def verificar_password():
   password = entrada_password.get()
   if password == "admin123":
      
      messagebox.showinfo("Acceso", "Acceso correcto")
      ventana.destroy()
  
      ventana2 = tk.Tk()
      ventana2.title ("Ventana Principal")
      ventana2.geometry("600x400")
      ventana2.configure(bg="#98fff1")

      etiqueta = tk.Label(ventana2, text="¡Bienvenido al sistema!", font=fuente_2, bg="#98fff1")
      etiqueta.pack(padx=20, pady=(150, 80))
   else:
      messagebox.showerror("Acceso", "Acceso denegado")

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Sistema de Acceso")
ventana.geometry("350x200")
ventana.configure(bg="#f5f8f8") # color de fondo claro

# Fuente personalizada
fuente_titulo = font.Font(family="Helvetica", size=14, weight="bold")
fuente_normal = font.Font(family="Helvetica", size=10)
fuente_2 = font.Font(family="Arial", size=60)

# Marco centrado
marco = tk.Frame(ventana, bg="#ffffff", bd=2, relief="groove")
marco.place(relx=0.5, rely=0.5, anchor="center")

# Etiqueta de título
etiqueta = tk.Label(marco, text="Ingrese su contraseña", font=fuente_titulo, bg="#ffffff")
etiqueta.pack(padx=20, pady=(15, 5))

# Campo de entrada de password
entrada_password = tk.Entry(marco, show="*", font=fuente_normal, width=25, bd=2, relief="solid")
entrada_password.pack(pady=5, padx=20)

# Botón de verificación
boton_verificar = tk.Button(
marco, text="Verificar acceso", command=verificar_password,
bg="#4CAF50", fg="white", font=fuente_normal, padx=10, pady=5,
activebackground="#45a049", relief="flat"
)
boton_verificar.pack(pady=(10, 15))

# Ejecutar la app
ventana.mainloop()