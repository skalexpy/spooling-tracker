from tkinter import *
from tkinter import ttk

import sv_ttk

from drawing import *
from list_colector import new_folder

PROJECT_NAME="25025"
BLOCK_LIST = {
    "NAME"          : ["BASIC","2", "3", "4","5","6"],
    "ATTRIBUTES"    : [("Circle")],
}
COUNTERS_LIST = {
    "NAME"          : ["BASIC"],
    "ATTRIBUTES"    : [("project",0)]
}

current_name = []
current_block = []
current_counter = []

def new_project():
    w_project = Toplevel()
    sv_ttk.set_theme("dark")    
    w_project.title("JOINT BLOCK EDITOR")

    w_project.grab_set()
    w_project.focus_set()

    config_space = Canvas(w_project, width=700, height=700, highlightthickness=0)
    config_space.grid(column=1,rowspan=11)

    w_button_list = [
    ("General", 0, 30, 10, General_config),
    ("Blocks", 1, 30, 10, Blocks_config), 
    ("Counters", 2, 30, 10, Counters_config),
    ("Cancel", 9, 30, 10, Cancel_config),
    ("Save", 10, 30, 10, Save_config)
    ]

    for text,row,x,y,action in w_button_list:
        if text =="Cancel":
            button = ttk.Button(w_project,text=text,width=x, command=lambda x=action: x(w_project))
            button.grid(row=row,column=0,padx=y,pady=y)
        else:
            button = ttk.Button(w_project,text=text,width=x, command=lambda x=action: x(config_space))
            button.grid(row=row,column=0,padx=y,pady=y)

    General_config(config_space)

    w_project.mainloop()

def open_project():
    pass

def edit_project():
    pass



def General_config(config_space):
    global current_name, BLOCK_LIST, COUNTERS_LIST
    listboxes=[""]
    
    def selection(event):
        print(listbox.get(listbox.curselection()))

    def edit_block_list():
        pass
    def delete_block_list(sel=listboxes[0]):
        try:
            del BLOCK_LIST[sel]
        except:
            print("The block selected is not in the list")
        
    def edit_counter_list():
        pass
    def delete_counter_list():
        pass

    config_space.delete("all")

    label_init = (25,100,50)
    label_list =[
                ("Project Name", "e", [], 100, label_init[0]+label_init[2]*1),
                ("Block list", "l", BLOCK_LIST["NAME"], 100, label_init[0]+label_init[2]*2),
                ("Counters list", "l", COUNTERS_LIST["NAME"], 100, label_init[0]+label_init[2]*4),
                ]
    button_list = [
                ("Edit",'', 490, label_init[0]+label_init[2]*2+10, edit_block_list),#1
                ("Delete",'', 490, label_init[0]+label_init[2]*2+50, delete_block_list),#2
                ("Edit",'', 490, label_init[0]+label_init[2]*4+10, edit_counter_list),#3
                ("Delete",'', 490, label_init[0]+label_init[2]*4+50, delete_counter_list),#4
                ("Add",20, 200, label_init[0]+label_init[2]*9, Add)
                ]

    for text, type, options, x, y in label_list:
        if type == "e":     #ENTRADA DE DATOS
            label = ttk.Label(config_space, text=f"{text}:", font=FONT, width=15)
            config_space.create_window(x,y, window=label)
            entry = ttk.Entry(config_space, width=30)
            config_space.create_window(x+300,y, window=entry)
            current_name.append(entry)
            entry.bind('<FocusOut>', on_value_change)

        elif type == "l":   #LISTADO
            label = ttk.Label(config_space, text=f"{text}:", font=FONT, width=15)
            config_space.create_window(x,y, window=label)
            listbox = Listbox(config_space, height=4)
            listboxes.append(text)
            for item in options:
                listbox.insert(options.index(item),item)
            listbox.bind("<<ListboxSelect>>", selection)
            config_space.create_window(x+255,y+40, window=listbox)
            
    
    for text, width, x,y,action in button_list:
        if text == "Add":
            button = ttk.Button(config_space, text=text, width=width, command=lambda x=action: x(name=current_name[0]))
            config_space.create_window(x,y, window=button)
        else:
            button = ttk.Button(config_space, text=text, width=width, command=lambda x=action: x(name=text))
            config_space.create_window(x,y, window=button)

def Blocks_config(config_space):
    global current_block

    config_space.delete("all")

    label_init = (25,100,50)
    label_list =[("Block Name", "e", [], 100, label_init[0]+label_init[2]*1),
                ("Counter Name", "c", COUNTERS_LIST["NAME"], 100, label_init[0]+label_init[2]*2),
                ("Shape", "c", SHAPES, 100, label_init[0]+label_init[2]*3),
                ("Weldtype", "e", [], 100, label_init[0]+label_init[2]*4),
                ("Location", "e", [], 100, label_init[0]+label_init[2]*5), 
                ("Prefix", "e", [], 100, label_init[0]+label_init[2]*6), 
                ("Sufix", "e", [], 100, label_init[0]+label_init[2]*7), 
                ("Comment", "e", [], 100, label_init[0]+label_init[2]*8), 
                ("Color", "c", COLORS, 100, label_init[0]+label_init[2]*9),
                ]
    button_list = [
                ("Add", 200, label_init[0]+label_init[2]*10, Add),
                ("Clear", 200, label_init[0]+label_init[2]*11, Clear)
                ]

    for text, type, options, x, y in label_list:
        if type == "e":
            label = ttk.Label(config_space, text=f"{text}:", font=FONT, width=15)
            config_space.create_window(x,y, window=label)
            entry = ttk.Entry(config_space, width=30)
            config_space.create_window(x+300,y, window=entry)
            if text=="Block Name":
                current_block.append(entry)
                entry.bind('<FocusOut>', on_value_change)
            else:
                current_block.append(entry)
                entry.bind('<FocusOut>', on_value_change)

        elif type == "c":
            label = ttk.Label(config_space, text=f"{text}:", font=FONT, width=15)
            config_space.create_window(x,y, window=label)
            combobox = ttk.Combobox(config_space, values=options, width=26)
            config_space.create_window(x+300,y, window=combobox)
            combobox.set(options[0])
            current_block.append(combobox)
            combobox.bind('<<ComboboxSelected>>', on_value_change)
    
    for text,x,y,action in button_list:
        if text =="Add":
            button = ttk.Button(config_space, text=text, width=20, command=lambda x=action: x(block=current_block))
            config_space.create_window(x+200,y, window=button)
        elif text == "Clear":
            button = ttk.Button(config_space, text=text, width=20, command=lambda x=action: x(config_space,"b"))
            config_space.create_window(x+200,y, window=button)

def Counters_config(config_space):
    global current_block

    config_space.delete("all")

    label_init = (25,100,50)
    label_list =[("Counter Name", "e", [], 100, label_init[0]+label_init[2]*1),
                ("Shape", "c", SHAPES, 100, label_init[0]+label_init[2]*2),
                ("Range", "c", ["PROJECT","ISOMETRIC"], 100, label_init[0]+label_init[2]*3),
                ]
    button_list = [
                ("Add", 200, label_init[0]+label_init[2]*4, Add),
                ("Clear", 200, label_init[0]+label_init[2]*5, Clear)
                ]

    for text, type, options, x, y in label_list:
        if type == "e":
            label = ttk.Label(config_space, text=f"{text}:", font=FONT, width=15)
            config_space.create_window(x,y, window=label)
            entry = ttk.Entry(config_space, width=30)
            config_space.create_window(x+300,y, window=entry)
            if text=="Block Name":
                current_block.append(entry)
                entry.bind('<FocusOut>', on_value_change)
            else:
                current_block.append(entry)
                entry.bind('<FocusOut>', on_value_change)

        elif type == "c":
            label = ttk.Label(config_space, text=f"{text}:", font=FONT, width=15)
            config_space.create_window(x,y, window=label)
            combobox = ttk.Combobox(config_space, values=options, width=26)
            config_space.create_window(x+300,y, window=combobox)
            combobox.set(options[0])
            current_block.append(combobox)
            combobox.bind('<<ComboboxSelected>>', on_value_change)
    
    for text,x,y,action in button_list:
        if text =="Add":
            button = ttk.Button(config_space, text=text, width=20, command=lambda x=action: x(block=current_block))
            config_space.create_window(x+200,y, window=button)
        elif text == "Clear":
            button = ttk.Button(config_space, text=text, width=20, command=lambda x=action: x(config_space,"b"))
            config_space.create_window(x+200,y, window=button)

def Save_config(config_space):
    config_space.delete("all")
    
    new_folder(PROJECT_NAME)
    new_folder(PROJECT_NAME+f"\{PROJECT_NAME} - isometrics")
    new_folder(PROJECT_NAME+f"\{PROJECT_NAME} - spooled isometrics")

    label = ttk.Label(config_space, text=f"PROJECT\nSAVED", font=FONT, width=15, justify="center")
    config_space.create_window(350,350, window=label)

    print("save")

def Cancel_config(w):
    w.destroy()

    

def on_value_change(event=None):
    widget = event.widget
    valor = widget.get()
    print(f"Valor cambiado: {valor}")

def Clear(config_space, site):
    config_space.delete("all")

    if site == "g":
        General_config(config_space)
    elif site == "b":
        Blocks_config(config_space)
    elif site == "c":
        Counters_config(config_space)

def Add(**kw):
    name = kw.get("name")
    block = kw.get("block")
    counter = kw.get("counter")

    if name:
        PROJECT_NAME = name.get()

        print(PROJECT_NAME)
    else:
        print("no hay nombre")
    if block:
        values = []

        for element in block:
            values.append(element.get())

        BLOCK_LIST["NAME"].append(values[0])
        BLOCK_LIST["ATTRIBUTES"].append(values[1:])

        print(BLOCK_LIST)
    else:
        print("no hay block")
    if counter:
        print(counter)
    else:
        print("no hay counter")