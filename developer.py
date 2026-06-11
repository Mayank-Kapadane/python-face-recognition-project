from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector as sql
import customtkinter
import cv2
class Developer:
    def __init__(self, root, width, height):
        self.root = root
        self.root.iconbitmap("./media/icon/icon.ico")
        self.root.iconbitmap("./media/icon/icon.ico")
        self.width = width - 30
        self.height = height - 100
        self.root.geometry(f"{self.width}x{self.height}+10+10")
        self.root.resizable(True, True)
        self.root.title("Student Attendance System with Face Recognition")
        title_width = self.width
        title_height = 45
        title_x = 0
        title_y = 0
        title_label = Label(self.root, text="DEVELOPER", font=("times new roman", 35, "bold"), bg="#fceade", fg="#151f5c")
        title_label.place(x=title_x,y=title_y,width=title_width,height=title_height)
        main_frame_y = title_y + title_height
        main_frame_height = self.height - main_frame_y
        main_frame = Frame(self.root, bd=2, bg="white")
        main_frame.place(x=0, y=main_frame_y , width=1506, height=main_frame_height )
        bg_img = Image.open("./media/main_menu_images/bg.jpg") 
        bg_img = bg_img.resize((self.width, self.height), Image.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(bg_img)
        bg_img_label=Label(main_frame, image=self.bg_img)
        bg_img_label.place(x=0, y=0,width=self.width, height=self.height)
        img_top = Image.open("./media/dev.png")
        img_top = img_top.resize((200,250),Image.LANCZOS)        
        self.photo_image_top = ImageTk.PhotoImage(img_top)
        label1 = Label(main_frame, image = self.photo_image_top)
        label1.place(x=200,y=200,width=200,height=200)
        dev_label = Label(main_frame,text="Hello my name is Mayank",font=("times new roman", 30),bg="#5f006f",foreground="white")
        dev_label.place(x=500,y=220,height=70)   
        dev2_label = Label(main_frame,text="I am Python Developer",font=("times new roman", 20), bg="#5f006f",foreground="white")
        dev2_label.place(x=500,y=290)   
        dev3_label = Label(main_frame,text="I am Python Developer",font=("times new roman", 20), bg="#5f006f",foreground="white")
        dev3_label.place(x=500,y=290)   
if __name__ == "__main__": 
    root = Tk()
    root.iconbitmap("./media/icon/icon.ico")
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview.Heading", 
                    font=("Arial", 12, "bold"),
                    background="#ed9d76",
                    foreground="white",
                    relief="raised")
    style.configure("Treeview", 
                    font=("Arial", 11),
                    rowheight=25)
    style.map("Treeview.Heading",
          background=[("active", style.lookup("Treeview.Heading", "background"))],
          foreground=[("active", style.lookup("Treeview.Heading", "foreground"))])
    style.map('Treeview', 
          background=[('selected', "#ffd1bb")],
          foreground=[('selected', '#000000')],
          relief=[('selected', 'solid')])
    style.map('Treeview', foreground=[('selected', 'black')])
    style.configure("TRadiobutton",
        font=("times new roman", 14, "bold"),
        background="#fed3bd",
        foreground="black",
        padding=4
    )
    style.map("TCheckbutton",
        background=[('active', '#f4bfa9')],
        foreground=[('disabled', 'gray')]
    )
    style.configure("TCombobox",
        font=("times new roman", 13, "bold"),
        padding=3,
        foreground="black",
        background="white"
    )
    style.layout("TCombobox",
        [
            ('Combobox.downarrow', {'side': 'right', 'sticky': 'ns'}),
            ('Combobox.padding', {
                'sticky': 'nswe',
                'children': [
                    ('Combobox.textarea', {'sticky': 'e'})
                ],
            })
        ]
    )
    style.map("TCombobox",
        fieldbackground=[('readonly', 'white')],
        background=[('active', 'white')],
        foreground=[('readonly', 'black')]
    )
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    app = Developer(root, screen_width, screen_height)
    root.mainloop()