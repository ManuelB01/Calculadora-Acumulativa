import tkinter as tk
from tkinter import messagebox, ttk
from Calculadora import dividir, es_finito, multiplicar, potenciar, raiz_cuadrada, restar, sumar

def main():
    ventana = tk.Tk()
    ventana.title("Calculadora")
    ventana.geometry("502x300")
    ventana.configure(bg="#00722e")
    ventana.columnconfigure(0, weight=1)
    ventana.columnconfigure(1, weight=1)

    def despedir():
        messagebox.showinfo(
            "Hasta pronto",
            "¡Gracias por usar la calculadora! :D\n",
            parent=ventana)
        ventana.destroy()
    ventana.protocol("WM_DELETE_WINDOW", despedir)

    tk.Label(
        ventana,
        text="Calculadora Acumulativa; primer proyecto",
        font=("Times New Roman", 16, "bold"),
        bg="#00722e",
        fg="white",
    ).grid(row=0, column=0, columnspan=2, padx=16, pady=(16, 10))

    tk.Label(
        ventana,
        text="Resultado actual / Primer número:",
        bg="#00722e",
        fg="white",
    ).grid(row=1, column=0, sticky="w", padx=16, pady=5)
    entrada_resultado = tk.Entry(
        ventana, width=24, bg="white", fg="black", insertbackground="black")
    entrada_resultado.grid(row=1, column=1, padx=16, pady=5, sticky="ew")

    tk.Label(
        ventana,
        text="Operación:",
        bg="#00722e",
        fg="white",
    ).grid(row=2, column=0, sticky="w", padx=16, pady=5)
    estilo = ttk.Style(ventana)
    estilo.theme_use("clam")
    estilo.configure(
        "White.TButton",
        background="white",
        foreground="black",
    )
    estilo.map(
        "White.TButton",
        background=[("pressed", "#d6d6d6"), ("active", "#e6e6e6")],
    )
    estilo.configure(
        "White.TCombobox",
        fieldbackground="white",
        background="white",
        foreground="black",
    )
    estilo.map(
        "White.TCombobox",
        fieldbackground=[("readonly", "white")],
        foreground=[("readonly", "black")],
    )
    selector_operacion = ttk.Combobox(
        ventana,
        values=(
            "Suma",
            "Resta",
            "Multiplicación",
            "División",
            "Potenciación",
            "Raíz cuadrada",),
        state="readonly",
        width=21,)
    selector_operacion.configure(style="White.TCombobox")
    selector_operacion.current(0)
    selector_operacion.grid(row=2, column=1, padx=16, pady=5, sticky="ew")

    tk.Label(
        ventana,
        text="Siguiente número:",
        bg="#00722e",
        fg="white",
    ).grid(row=3, column=0, sticky="w", padx=16, pady=5)
    entrada_numero = tk.Entry(
        ventana, width=24, bg="white", fg="black", insertbackground="black")
    entrada_numero.grid(row=3, column=1, padx=16, pady=5, sticky="ew")
    entrada_numero.bind("<Return>", lambda event=None: aplicar_operacion())

    def aplicar_operacion():
        try:
            resultado = float(entrada_resultado.get())
        except ValueError:
            messagebox.showerror("Dato inválido", "Escribe un número en el campo del resultado.")
            return
        if not es_finito(resultado):
            messagebox.showerror("Dato inválido", "Infinitos y NaN no son válidos.")
            return
        operacion = selector_operacion.get()
        if operacion == "Raíz cuadrada":
            try:
                resultado = raiz_cuadrada(resultado)
            except ValueError as error:
                messagebox.showerror(
                    "Operación inválida",
                    str(error))
                return
        else:
            try:
                numero = float(entrada_numero.get())
            except ValueError:
                messagebox.showerror("Dato inválido", "Escribe un número en ambos campos.")
                return
            if not es_finito(numero):
                messagebox.showerror("Dato inválido", "Infinitos y NaN no son válidos.")
                return

        if operacion == "Suma":
            resultado = sumar(resultado, numero)
        elif operacion == "Resta":
            resultado = restar(resultado, numero)
        elif operacion == "Multiplicación":
            resultado = multiplicar(resultado, numero)
        elif operacion == "División":
            try:
                resultado = dividir(resultado, numero)
            except (ValueError, ZeroDivisionError) as error:
                messagebox.showerror("Operación inválida", str(error))
                return
        elif operacion == "Potenciación":
            try:
                resultado = potenciar(resultado, numero)
            except (ValueError, ZeroDivisionError) as error:
                messagebox.showerror("Operación inválida", str(error))
                return
            except OverflowError:
                messagebox.showerror("Operación inválida", "No se puede calcular la potencia con los valores indicados.")
                return
        if resultado == -0.0:
            resultado = 0.0
        if not es_finito(resultado):
            messagebox.showerror("Operación inválida", "El resultado no es finito.")
            return

        entrada_resultado.delete(0, tk.END)
        entrada_resultado.insert(0, str(resultado))
        entrada_numero.delete(0, tk.END)
        entrada_numero.focus_set()

    def nuevo_calculo():
        entrada_resultado.delete(0, tk.END)
        entrada_numero.delete(0, tk.END)
        entrada_resultado.focus_set()

    ttk.Button(
        ventana,
        text="Aplicar operación",
        command=aplicar_operacion,
        style="White.TButton",
    ).grid(row=4, column=0, padx=16, pady=14)
    ttk.Button(
        ventana,
        text="Nuevo cálculo",
        command=nuevo_calculo,
        style="White.TButton",
    ).grid(row=4, column=1, padx=16, pady=14, sticky="e")

    ventana.update_idletasks()
    ancho = ventana.winfo_width()
    alto = ventana.winfo_height()
    posicion_x = (ventana.winfo_screenwidth() - ancho) // 2
    posicion_y = (ventana.winfo_screenheight() - alto) // 2
    ventana.geometry(f"{ancho}x{alto}+{posicion_x}+{posicion_y}")

    ventana.withdraw()

    bienvenida = tk.Toplevel(ventana)
    bienvenida.title("Que tal!")
    bienvenida.configure(bg="#00722e")
    bienvenida.resizable(False, False)
    tk.Label(
        bienvenida,
        text=(
            "¡Bienvenido! Esta es una calculadora que permite realizar operaciones acumulativas.\n"
            "Puedes elegir una operación distinta en cada paso y el resultado se acumulará. \n"
            "Esta calculadora puede manejar números muy grandes, pero infinitos y NaN no son válidos."),
        bg="#00722e",
        fg="white",
        justify="center",
        wraplength=360,
        padx=20,
        pady=20,
    ).pack()

    def abrir_calculadora():
        bienvenida.destroy()
        ventana.deiconify()
        ventana.lift()
        entrada_resultado.focus_set()

    ttk.Button(
        bienvenida,
        text="Vamos a darle!",
        command=abrir_calculadora,
        style="White.TButton",
    ).pack(pady=(0, 16))
    bienvenida.protocol("WM_DELETE_WINDOW", abrir_calculadora)
    bienvenida.update_idletasks()
    bienvenida.geometry(
        f"+{(bienvenida.winfo_screenwidth() - bienvenida.winfo_width()) // 2}"
        f"+{(bienvenida.winfo_screenheight() - bienvenida.winfo_height()) // 2}")
    ventana.mainloop()

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma terminado")
    except Exception as e:
        print(f"Error al iniciar la calculadora: {e}")