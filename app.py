# app.py
import tkinter as tk
from tkinter import ttk, messagebox
import store

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Inventario simple")
        self.geometry("700x400")

        self.nombre = tk.StringVar()
        self.categoria = tk.StringVar()
        self.precio = tk.StringVar()
        self.stock = tk.StringVar(value="0")
        self.min_stock = tk.StringVar(value="0")

        self._crear_formulario()
        self._crear_tabla()
        self._actualizar_tabla()

    def _crear_formulario(self):
        frm = ttk.LabelFrame(self, text="Agregar producto")
        frm.pack(fill="x", padx=10, pady=10)

        ttk.Label(frm, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
        ttk.Entry(frm, textvariable=self.nombre, width=20).grid(row=0, column=1)

        ttk.Label(frm, text="Categoría:").grid(row=0, column=2, padx=5, pady=5)
        ttk.Entry(frm, textvariable=self.categoria, width=15).grid(row=0, column=3)

        ttk.Label(frm, text="Precio:").grid(row=0, column=4, padx=5, pady=5)
        ttk.Entry(frm, textvariable=self.precio, width=8).grid(row=0, column=5)

        ttk.Label(frm, text="Stock:").grid(row=0, column=6, padx=5, pady=5)
        ttk.Entry(frm, textvariable=self.stock, width=5).grid(row=0, column=7)

        ttk.Button(frm, text="Agregar", command=self._agregar).grid(row=0, column=8, padx=10)

    def _crear_tabla(self):
        cols = ("id", "nombre", "categoria", "precio", "stock", "min_stock")
        self.tree = ttk.Treeview(self, columns=cols, show="headings")
        for c in cols:
            self.tree.heading(c, text=c.capitalize())
        self.tree.pack(expand=True, fill="both", padx=10, pady=10)

    def _agregar(self):
        try:
            nombre = self.nombre.get().strip()
            categoria = self.categoria.get().strip()
            precio = float(self.precio.get())
            stock = int(self.stock.get())
            store.add_item(nombre, categoria, precio, stock, 0)
            self._actualizar_tabla()
            messagebox.showinfo("Éxito", "Producto agregado correctamente")
            self.nombre.set("")
            self.categoria.set("")
            self.precio.set("")
            self.stock.set("0")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo agregar: {e}")

    def _actualizar_tabla(self):
        for fila in self.tree.get_children():
            self.tree.delete(fila)
        for it in store.list_items():
            self.tree.insert("", "end", values=(
                it["id"], it["nombre"], it["categoria"], it["precio"], it["stock"], it["min_stock"]
            ))

if __name__ == "__main__":
    App().mainloop()
