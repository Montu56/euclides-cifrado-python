import tkinter as tk
from tkinter import messagebox

# -----------------------------
# Algoritmo de Euclides simple
# -----------------------------
def euclides(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# -----------------------------
# Algoritmo extendido de Euclides
# Devuelve (mcd, x, y) donde: ax + by = mcd
# -----------------------------
def euclides_extendido(a, b):
    if b == 0:
        return (a, 1, 0)
    else:
        d, x1, y1 = euclides_extendido(b, a % b)
        x, y = y1, x1 - (a // b) * y1
        return (d, x, y)

# -----------------------------
# Función para calcular inverso multiplicativo
# -----------------------------
def inverso_modular(a, n):
    d, x, y = euclides_extendido(a, n)
    if d != 1:
        return None  # No existe inverso
    else:
        return x % n

# -----------------------------
# Función principal al presionar "Calcular"
# -----------------------------
def calcular():
    try:
        n = int(entry_n.get())
        a = int(entry_a.get())
        b = int(entry_b.get())

        # Validar rango de beta
        if not (0 < b < n):
            messagebox.showerror("Error", "β debe pertenecer al intervalo (0, n)")
            return

        # Verificar si a tiene inverso
        mcd = euclides(a, n)
        if mcd != 1:
            messagebox.showerror("Sin inverso", f"MCD({a},{n}) = {mcd}. No existe inverso multiplicativo.")
            return

        inv_a = inverso_modular(a, n)

        # Mostrar resultados
        cifrado = f"C = ({a} * P + {b}) mod {n}"
        descifrado = f"P = ({inv_a} * (C - {b})) mod {n}"

        label_result.config(
            text=f"✅ MCD({a},{n}) = 1 → Existe inverso.\n"
                 f"α⁻¹ mod n = {inv_a}\n\n"
                 f"🔒 Cifrado: {cifrado}\n"
                 f"🔓 Descifrado: {descifrado}"
        )

    except ValueError:
        messagebox.showerror("Error", "Por favor ingresa valores numéricos válidos.")

# -----------------------------
# Interfaz gráfica (Tkinter)
# -----------------------------
ventana = tk.Tk()
ventana.title("Algoritmo de Euclides y Cifrado Modular")

tk.Label(ventana, text="Ingrese los valores:", font=("Arial", 12, "bold")).pack(pady=5)

frame_inputs = tk.Frame(ventana)
frame_inputs.pack()

ventana.configure(bg="#FFCC80")     # Fondo naranja claro

tk.Label(frame_inputs, text="n: ").grid(row=0, column=0)
entry_n = tk.Entry(frame_inputs, width=10)
entry_n.grid(row=0, column=1)

tk.Label(frame_inputs, text="α: ").grid(row=1, column=0)
entry_a = tk.Entry(frame_inputs, width=10)
entry_a.grid(row=1, column=1)

tk.Label(frame_inputs, text="β: ").grid(row=2, column=0)
entry_b = tk.Entry(frame_inputs, width=10)
entry_b.grid(row=2, column=1)

tk.Button(ventana, text="Calcular", command=calcular, bg="lightgreen").pack(pady=10)
label_result = tk.Label(ventana, text="", font=("Courier", 10), justify="left")
label_result.pack(pady=10)


ventana.mainloop()
