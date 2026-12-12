import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import cv2
from PIL import Image, ImageTk


class VisorImagen:
	def __init__(self, root):
		self.root = root
		self.root.title("Visor de imágenes")
		self.root.geometry("1000x750")
		self.imagen_vista = None

		barra = ttk.Frame(root, padding=8)
		barra.pack(fill="x")
		ttk.Button(barra, text="Nueva imagen", command=self.seleccionar_imagen).pack(side="left")

		self.vista = ttk.Label(
			root,
			text="Selecciona una imagen para mostrarla en escala de grises",
			anchor="center",
		)
		self.vista.pack(fill="both", expand=True, padx=12, pady=12)

		imagen_inicial = Path(__file__).with_name("logo.png")
		if imagen_inicial.is_file():
			self.mostrar_imagen(imagen_inicial)

	def seleccionar_imagen(self):
		ruta = filedialog.askopenfilename(
			parent=self.root,
			title="Seleccionar imagen",
			filetypes=[
				("Imágenes", "*.png *.jpg *.jpeg *.bmp *.tif *.tiff"),
				("Todos los archivos", "*.*"),
			],
		)
		if ruta:
			self.mostrar_imagen(Path(ruta))

	def mostrar_imagen(self, ruta):
		imagen = cv2.imread(str(ruta), cv2.IMREAD_GRAYSCALE)
		if imagen is None:
			messagebox.showerror("Error", "No se pudo abrir la imagen seleccionada.", parent=self.root)
			return

		destino = Path(__file__).with_name("grises.jpg")
		if not cv2.imwrite(str(destino), imagen):
			messagebox.showerror("Error", "No se pudo guardar grises.jpg.", parent=self.root)
			return

		vista = Image.fromarray(imagen)
		vista.thumbnail((960, 650), Image.Resampling.LANCZOS)
		self.imagen_vista = ImageTk.PhotoImage(vista)
		self.vista.configure(image=self.imagen_vista, text="")


raiz = tk.Tk()
app = VisorImagen(raiz)
raiz.mainloop()