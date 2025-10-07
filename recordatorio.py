import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
import pywhatkit as kit
from datetime import datetime
import time

class RecordatorioPagosApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Recordatorio de Pagos - Academia de Danza POSITIVA 💃")
        self.root.geometry("700x500")
        self.root.resizable(False, False)

        self.df = None

        # Botones principales
        tk.Button(root, text="📂 Cargar Excel", command=self.cargar_excel, bg="#d6eaf8", width=15).pack(pady=10)
        tk.Button(root, text="📤 Enviar recordatorios", command=self.enviar_recordatorios, bg="#aed6f1", width=20).pack(pady=5)

        # Tabla de datos
        columnas = ("Nombre", "Teléfono", "Fecha de vencimiento", "Estado")
        self.tabla = ttk.Treeview(root, columns=columnas, show="headings", height=15)
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=150)
        self.tabla.pack(padx=10, pady=10)

    def cargar_excel(self):
        ruta = filedialog.askopenfilename(filetypes=[("Archivos Excel", "*.xlsx")])
        if not ruta:
            return
        try:
            self.df = pd.read_excel(ruta, dtype={"Teléfono": str})
            self.actualizar_tabla()
            messagebox.showinfo("Éxito", "Archivo cargado correctamente ✅")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo leer el archivo:\n{e}")

    def actualizar_tabla(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        for _, fila in self.df.iterrows():
            self.tabla.insert("", "end", values=list(fila))

    def enviar_recordatorios(self):
        if self.df is None:
            messagebox.showwarning("Atención", "Primero cargá un archivo Excel.")
            return

        hoy = datetime.now().date()
        enviados = 0

        for _, fila in self.df.iterrows():
            nombre = fila["Nombre"]
            telefono = str(fila["Teléfono"]).replace("+", "").replace(" ", "").strip()
            fecha_venc = fila["Fecha de vencimiento"]

            # Validación del número
            telefono = telefono.replace(" ", "").replace("-", "")
            if telefono.startswith("+"):
                telefono = telefono[1:]
            if not telefono.startswith("595"):
                telefono = "595" + telefono.lstrip("0")  # Asegura el código de país para paraguay


            if pd.isna(fecha_venc):
                continue
            fecha_venc = pd.to_datetime(fecha_venc).date()
            estado = str(fila["Estado"]).lower()

            # Condición: pago pendiente y vence dentro de 3 días
            if estado == "pendiente" and (0 <= (fecha_venc - hoy).days <= 3):
                mensaje = f"💃 Hola {nombre}! POSITIVA DANCE Te recuerda que tu cuota vence el {fecha_venc}. ¡Gracias por seguir bailando con nosotras! 💛"
                try:
                    kit.sendwhatmsg_instantly(f"+{telefono}", mensaje)
                    enviados += 1
                    time.sleep(5)  # Espera para evitar bloqueos
                except Exception as e:
                    print(f"Error al enviar a {nombre}: {e}")

        messagebox.showinfo("Finalizado", f"Recordatorios enviados: {enviados}")

# Ejecutar app
if __name__ == "__main__":
    root = tk.Tk()
    app = RecordatorioPagosApp(root)
    root.mainloop()
