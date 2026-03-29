import tkinter as tk
from tkinter import messagebox

# Crear ventana principal
root = tk.Tk()
root.title("Lista de Tareas")
root.geometry("400x400")

# Lista para almacenar tareas (texto + estado)
tareas = []

# Función para actualizar Listbox
def actualizar_lista():
    listbox.delete(0, tk.END)
    for tarea, completada in tareas:
        if completada:
            listbox.insert(tk.END, "✔ " + tarea)
        else:
            listbox.insert(tk.END, tarea)

# Añadir tarea
def agregar_tarea(event=None):
    texto = entry.get().strip()
    if texto == "":
        messagebox.showwarning("Aviso", "Ingrese una tarea")
        return
    tareas.append((texto, False))
    entry.delete(0, tk.END)
    actualizar_lista()

# Marcar como completada
def completar_tarea():
    try:
        index = listbox.curselection()[0]
        texto, estado = tareas[index]
        tareas[index] = (texto, True)
        actualizar_lista()
    except:
        messagebox.showwarning("Aviso", "Seleccione una tarea")

# Eliminar tarea
def eliminar_tarea():
    try:
        index = listbox.curselection()[0]
        tareas.pop(index)
        actualizar_lista()
    except:
        messagebox.showwarning("Aviso", "Seleccione una tarea")

# Evento doble clic (extra)
def doble_click(event):
    completar_tarea()

# Entrada de texto
entry = tk.Entry(root, width=30)
entry.pack(pady=10)
entry.bind("<Return>", agregar_tarea)  # Enter agrega tarea

# Botones
btn_agregar = tk.Button(root, text="Añadir Tarea", command=agregar_tarea)
btn_agregar.pack(pady=5)

btn_completar = tk.Button(root, text="Marcar como Completada", command=completar_tarea)
btn_completar.pack(pady=5)

btn_eliminar = tk.Button(root, text="Eliminar Tarea", command=eliminar_tarea)
btn_eliminar.pack(pady=5)

# Listbox
listbox = tk.Listbox(root, width=40, height=10)
listbox.pack(pady=10)

# Evento doble clic
listbox.bind("<Double-Button-1>", doble_click)

# Ejecutar app
root.mainloop()
