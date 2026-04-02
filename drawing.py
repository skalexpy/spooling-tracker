LINE_WIDTH = 2
BLOCK_SIZE = 15

FONT = ("Arial",10,"bold")
BASIC_FONT_BUTTONS = ("Arial",8,"bold")
COLORS = [
    "white", "black", "red", "green", "blue", "cyan", 
    "yellow", "magenta", "gray", "grey", "lightgray", 
    "darkgray", "lightblue", "darkblue", "lightgreen", 
    "darkgreen", "lightred", "darkred", "pink", "orange",
    "purple", "brown", "violet", "indigo", "maroon",
    "turquoise", "gold", "silver", "navy", "olive",
    "teal", "aqua", "lime", "coral", "salmon"
]

SHAPES = ["Square", "Circle", "4Q_Square", "3Q_Square", "4Q_Circle", "3Q_Circle"]

def line(canvas, point_1, point_2, color):
    canvas.create_line(point_1[0],point_1[1],point_2[0],point_2[1],fill=color, width=LINE_WIDTH)

def square(canvas, point_1, point_2, color, l_width, size):

    line(canvas,(point_1[0],point_1[1]),(point_2[0],point_2[1]),color)

    canvas.create_rectangle(point_2[0]-size,point_2[1]+size,
                       point_2[0]+size,point_2[1]-size,
                       fill="white", outline=color, width=l_width)
    print("square")

def circle(canvas, point_1, point_2, color, l_width, size):
    line(canvas,(point_1[0],point_1[1]),(point_2[0],point_2[1]),color)

    canvas.create_oval(point_2[0]-size,point_2[1]+size,
                       point_2[0]+size,point_2[1]-size,
                       fill="white", outline=color, width=l_width)
    print("circle")