from tkinter import *
from tkinter import ttk

import sv_ttk

from list_colector import *
from joint_system import BDD
from drawing import *
from project_manager import *

project = BDD()

# --------------------------- VARIABLES ------------------------------- #
A3_HEIGHT = 842
A3_WIDTH = 1191

BLOCK_COUNTER = 2
FIRST_POINT = ()
SECOND_POINT = ()

PDF_IN_FOLDER = pdf_list()

CURRENT_ISO = []

SELECTED_BLOCK = [0]

# ----------------------- FUNCIONES PROPIAS --------------------------- #

def importPDF():
    global SHOWING_PDF, CURRENT_ISO

    name_current_pdf = pdf_input_box.get()

    if (name_current_pdf+".pdf") in PDF_IN_FOLDER:
        root = "Listado de planos\\"+name_current_pdf+".pdf"
        CURRENT_ISO = pdf_input_box.get()

    try:
        SHOWING_PDF = select_page(root)
        pdf_image = pdf_canvas.create_image(A3_WIDTH/2+10,A3_HEIGHT/2+10, image = SHOWING_PDF)
        pdf_canvas.itemconfig(pdf_image, image = SHOWING_PDF)  
    except UnboundLocalError:
        print("no existe ese documento")
        pdf_input_box.focus()
    
def exportPDF():
    print("export")

def pressed_key(event):    
    if event.keysym == 'Return':
        importPDF()
        window.focus_set()

def C_pressed_key(event):

    if len(CURRENT_ISO)>0:
        if event.keysym == 'a' or event.keysym == 'A':
            add_funtion()
        elif event.keysym == 'd' or event.keysym == 'D':
            delete_function()
        elif event.keysym in ("1","2","3","4","5","6","7","8","9","0"):
            print(f"{event.keysym}")
            try:
                SELECTED_BLOCK[0]=(project.block_type_list[int(f"{event.keysym}")-1])
            except IndexError:
                print("No more Block prep, create a new one")

def add_funtion():
    print("añadir")
    window.bind("<Button-1>", on_left_click)   

def on_left_click(event):
    global BLOCK_COUNTER, SELECTED_BLOCK, FIRST_POINT, SECOND_POINT
    
    if BLOCK_COUNTER==2:
        FIRST_POINT = int(event.x),int(event.y)
    
    print(int(event.x),int(event.y))
    
    if (BLOCK_COUNTER==1):
        SECOND_POINT = int(event.x),int(event.y)

    BLOCK_COUNTER -=1
    if (BLOCK_COUNTER==0):
        window.unbind("<Button-1>")

        project.add_joint()

        try:
            SELECTED_BLOCK[0].block_drawing(pdf_canvas,(FIRST_POINT[0],FIRST_POINT[1]),(SECOND_POINT[0],SECOND_POINT[1]))
        except AttributeError:
            print("No block selected")

        BLOCK_COUNTER=2

def delete_function():
    print("eliminar")

# ---------------------------- UI SETUP ------------------------------- #
window = Tk() 
sv_ttk.set_theme("dark")
window.title("Traming")
window.config(padx=20,pady=20)

alto_pantalla = window.winfo_screenheight()
ancho_pantalla = window.winfo_screenwidth()
window.geometry(f"{ancho_pantalla}x{alto_pantalla}")

window.bind('<Key>', pressed_key)
window.bind('<Control-Key>', C_pressed_key)

w_button_list = [
    ("NEW PROJECT",     0, 0, 20, 10, new_project),
    ("OPEN PROJECT",    0, 1, 20, 10, open_project), 
    ("EDIT PROJECT",    0, 2, 20, 10, edit_project),
    ("SAVE BDD",        1, 0, 20, 10, project.save_data),
    ("IMPORT",          1, 3, 20, 10, importPDF),
    ("EXPORT",          1, 4, 20, 10, exportPDF)
]

for text,row,column,width,pad,action in w_button_list:
    button = ttk.Button(window,text=text,width=width, command=action)
    button.grid(row=row,column=column,padx=pad,pady=pad)

#SEARCH BOX
pdf_input_box = ttk.Entry(width=45)
pdf_input_box.focus()
pdf_input_box.grid(row=0,column=3,columnspan=2)

#PDF CANVAS
pdf_canvas = Canvas(width=A3_WIDTH, height=A3_HEIGHT, bg="green", highlightthickness=10)
pdf_canvas.grid(row=2, column=0,columnspan=len(w_button_list))

window.mainloop()

