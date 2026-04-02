import os
import fitz
import io
from tkinter import *
from PIL import Image, ImageTk

#PDF FUNCTIONS#
def pdf_list():
    carpeta = "Listado de planos"
    all_pdf = os.listdir(carpeta)

    return all_pdf

def select_page(root):
    doc = fitz.open(root)
    pag_pdf = doc[0]

    pdf_image = pag_pdf.get_pixmap()
    img_data = pdf_image.tobytes("ppm")

    img_pil = Image.open(io.BytesIO(img_data))
    img_tk = ImageTk.PhotoImage(img_pil)

    doc.close()  

    return img_tk

from pathlib import Path

#FOLDER FUNCTIONS#


def new_folder(name):
    new_project = Path(f".venv\{name}")
    new_project.mkdir(exist_ok=True)
