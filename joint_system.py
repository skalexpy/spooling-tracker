import pandas
from tkinter import *

from drawing import *

MEMORY = {
    "JOINT" : ".venv\joints_data.csv",
    "BLOCK" : ".venv'\'block_data.csv",
    "COUNT" : ".venv\count_data.csv",
}

class Block():
    def __init__(self,**kw):
        self.shape =kw.get("shape")

        self.weld_type = kw.get("weldtype")
        self.weld_location = kw.get("location")
        self.weld_prefix = kw.get("prefix")
        self.weld_sufix = kw.get("sufix")
        self.comment = kw.get("comment")
        self.color = kw.get("color")

    def block_drawing(self, canvas, point_1, point_2, l_width = 2, size = 15):
        if self.shape == "square":
            square(canvas, point_1, point_2, self.color, l_width, size)
        elif self.shape == "circle":
            circle(canvas, point_1, point_2, self.color, l_width, size)

class Joint():
    def __init__(self,**kw):
        self.block_type= kw.get("blocktype")
        self.weld_id = kw.get("num")
        self.arrow = kw.get("pos_arrow")
        self.globe = kw.get("pos_globe")

class BDD():
    def __init__(self):

        self.block_type_list = []

        self.block_counter = {
            "name" : ["joint"],
            "value" : [0],
        }

        self.JOINT_LIST = {
                "ISO" :  [],
                "JOINT" :  [],
            }

        try:
            data = pandas.read_csv(MEMORY["JOINT"],sep=";")
            self.JOINT_LIST["ISO"] = data["ISO"].tolist()
            self.JOINT_LIST["JOINT"] = data["JOINT"].tolist()
        except FileNotFoundError:
            print("File not Found")
            try:
                df = pandas.DataFrame(self.JOINT_LIST)
                df.to_csv(MEMORY["JOINT"], index=False, encoding='utf-8', sep=';', header=True)
                print("A new empty one has been created")
            except:
                print("No memory could be found for this project")

    def add_block_type(self):
        def pressed_key(event):    
            if event.keysym == 'Return':
                accepted_block()

        def accepted_block():
            newshape = shape_block.get()
            newweldtype = weldtype_block.get()
            newlocation = location_block.get()
            newprefix = prefix_block.get()
            newsufix = sufix_block.get()
            newcomment = comment_block.get()
            newcolor = color_block.get()

            new_block_type = Block(shape=newshape, 
                                   weldtype=newweldtype, 
                                   location=newlocation, 
                                   prefix=newprefix, 
                                   sufix=newsufix, 
                                   comment=newcomment,
                                   color=newcolor)
            self.block_type_list.append(new_block_type)

            print(len(self.block_type_list))
            w_add_block.destroy()

        def apply_block():
            block_show.delete("all")
            canvas_center = (50+2.5,50+2.5)

            newshape = shape_block.get()
            newweldtype = weldtype_block.get()
            newlocation = location_block.get()
            newprefix = prefix_block.get()
            newsufix = sufix_block.get()
            newcomment = comment_block.get()
            newcolor = color_block.get()

            new_block_type = Block(shape=newshape, 
                                   weldtype=newweldtype, 
                                   location=newlocation, 
                                   prefix=newprefix, 
                                   sufix=newsufix, 
                                   comment=newcomment,
                                   color=newcolor)
            
            new_block_type.block_drawing(block_show,canvas_center,canvas_center,size=30)
            block_show.create_text(canvas_center,text=f"{newprefix}00{newsufix}",font=FONT,fill="red")

        w_add_block = Toplevel()
        w_add_block.title("JOINT BLOCK EDITOR")
        w_add_block.config(padx=20,pady=20,bg="white")

        w_add_block.bind('<Key>', pressed_key)

        w_add_block.grab_set()
        w_add_block.focus_set()

        block_show = Canvas(w_add_block, width=100, height=100, bg="blue", highlightthickness=3)
        block_image = block_show.create_image(w_add_block.winfo_width()/2/2+10,w_add_block.winfo_height()/2+10)
        block_show.grid(padx=15, row=0, column=0, rowspan=6)

        shape_block_label = Label(w_add_block, text="Shape:",font=FONT, bg="white")
        shape_block_label.grid(sticky="w",row=1,column=1)
        weldtype_block_label = Label(w_add_block, text="Weld Type :",font=FONT, bg="white")
        weldtype_block_label.grid(sticky="w",row=2,column=1)
        location_block_label = Label(w_add_block, text="Location:",font=FONT, bg="white")
        location_block_label.grid(sticky="w",row=3,column=1)
        prefix_block_label = Label(w_add_block, text="Prefix:",font=FONT, bg="white")
        prefix_block_label.grid(sticky="w",row=4,column=1)
        sufix_block_label = Label(w_add_block, text="Sufix:",font=FONT, bg="white")
        sufix_block_label.grid(sticky="w",row=5,column=1)
        comment_block_label = Label(w_add_block, text="Comment:",font=FONT, bg="white")
        comment_block_label.grid(sticky="w",row=6,column=1)
        color_block_label = Label(w_add_block, text="Color:",font=FONT, bg="white")
        color_block_label.grid(sticky="w",row=7,column=1)

        shape_block = Entry(w_add_block, width=30,highlightthickness=2, highlightcolor="black")
        shape_block.grid(row=1,column=2, columnspan=4)
        weldtype_block = Entry(w_add_block, width=30,highlightthickness=2, highlightcolor="black")
        weldtype_block.grid(row=2,column=2, columnspan=4)
        location_block = Entry(w_add_block, width=30,highlightthickness=2, highlightcolor="black")
        location_block.grid(row=3,column=2, columnspan=4)
        prefix_block = Entry(w_add_block, width=30,highlightthickness=2, highlightcolor="black")
        prefix_block.grid(row=4,column=2, columnspan=4)
        sufix_block = Entry(w_add_block, width=30,highlightthickness=2, highlightcolor="black")
        sufix_block.grid(row=5,column=2, columnspan=4)
        comment_block = Entry(w_add_block, width=30,highlightthickness=2, highlightcolor="black")
        comment_block.grid(row=6,column=2, columnspan=4)
        color_block = Entry(w_add_block, width=30,highlightthickness=2, highlightcolor="black")
        color_block.grid(row=7,column=2, columnspan=4)
        
        cancel_button = Button(w_add_block, width=7, text="Cancel", command=w_add_block.destroy)
        cancel_button.grid(row=8, column=3, pady=10, sticky="e")

        adding_button = Button(w_add_block, width=7, text="Accept", command=accepted_block)
        adding_button.grid(row=8, column=4, pady=10, sticky="e")

        adding_button = Button(w_add_block, width=7, text="Apply", command=apply_block)
        adding_button.grid(row=8, column=5, pady=10, sticky="e")

    def add_joint(self):

        w_add_joint = Toplevel()
        w_add_joint.title("")
        w_add_joint.config(padx=20,pady=20,bg="white")

        w_add_joint.grab_set()
        w_add_joint.focus_set()

        id_label = Label(w_add_joint, text="Joint ID:",font=FONT, bg="white")
        id_label.grid(sticky="w",row=0,column=0)

        id = Entry(w_add_joint, width=30,highlightthickness=2, highlightcolor="black")
        id.focus()
        id.insert(END,"numero que toque")
        id.grid(row=0,column=1)

        generate_button = Button(w_add_joint, width=7, text="Cancel", command=w_add_joint.destroy)
        generate_button.grid(row=2, column=0, pady=10, sticky="e")

        adding_button = Button(w_add_joint, width=7, text="Accept", command=w_add_joint.destroy)
        adding_button.grid(row=2, column=1, pady=10, sticky="e")

        w_add_joint.update()

    def delete_joint(self,isometric,joint_id):
        pass

    def show_isometric(self, isometric):
        for x in range(len(self.JOINT_LIST["ISO"])):
            if isometric == self.JOINT_LIST['ISO'][x]:
                print(f"{self.JOINT_LIST['ISO'][x]},{self.JOINT_LIST['JOINT'][x]}")

    def edit_joint(self,isometric):
        pass

    def save_data(self):

        self.JOINT_LIST = {
            "ISO" :  ["nueva 1","nueva 1","nueva 1","nueva 1","nueva 2","nueva 2","nueva 2","nueva 2"],
            "JOINT" :  [(1,1,2,3,4),(1,1,2,3,4),(1,1,2,3,4),(1,1,2,3,4),(2,1,2,3,4),(2,1,2,3,4),(2,1,2,3,4),(2,1,2,3,4)],
        }

        df = pandas.DataFrame(self.JOINT_LIST)
        try:
            df.to_csv(MEMORY["JOINT"], index=False, encoding='utf-8', sep=';', header=True)
        except:
            print("El listado de uniones no se ha podido guardar")

        print("data saved")
