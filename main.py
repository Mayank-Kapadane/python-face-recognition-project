from tkinter import *
from tkinter import ttk 
from PIL import Image, ImageTk
from student import Student
import os
from train import Train
from face_recognition import Face_Recognition
from attedence import Attendence
from developer import Developer
from help import Help
import tkinter
from time import strftime
class Face_Recognition_System:
    def __init__(self, root, width, height):
        self.root = root
        self.width = width
        self.height = height
        self.root.title("Student Attendance System with Face Recognition")
        self.root.geometry(f"{width-30}x{height-100}+10+10")
        bg_img = Image.open("./media/main_menu_images/bg.jpg") 
        bg_img = bg_img.resize((width-30, height-100), Image.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(bg_img)
        bg_img_label=Label(self.root, image=self.bg_img)
        bg_img_label.place(x=0, y=0,width=width-30, height=height-100) 
        w1 = width-30
        h1 = 192
        img_1 = Image.open("./media/main_menu_images/image.jpg") 
        img_1 = img_1.resize((w1, h1), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img_1)
        f_1b1=Label(self.root, image=self.photoimg)
        f_1b1.place(x=0, y=0, width=w1, height=h1)
        def time():
            string = strftime("%H:%M:%S %p")
            lbl.config(text = string)
            lbl.after(1000, time)
        lbl = Label(f_1b1, font = ('times new roman',14, "bold"),background="white",foreground="blue")
        lbl.place(x=0,y=0,width=150, height=30)
        time()
        icon_width = 232
        icon_height = 191
        icon1 = Image.open("./media/button_icon/bt_icon1.png")
        icon1=icon1.resize((icon_width, icon_height), Image.LANCZOS)
        self.icon1 = ImageTk.PhotoImage(icon1)
        b1 = Button(bg_img_label, command=self.student_details ,  image=self.icon1, cursor="hand2")
        b1.place(x=68,y=200, width=icon_width, height=icon_height)
        b1_1 = Button(bg_img_label, command=self.student_details , text="Student Details",font=("times new roman", 15, "bold"), bg="black", fg="white", cursor="hand2")
        b1_1.place(x=68,y=391, width=icon_width, height=50)
        icon2 = Image.open("./media/button_icon/bt_icon2.png")
        icon2=icon2.resize((icon_width, icon_height), Image.LANCZOS)
        self.icon2 = ImageTk.PhotoImage(icon2)
        b2 = Button(bg_img_label, image=self.icon2, cursor="hand2")
        b2 = Button(bg_img_label, image=self.icon2, cursor="hand2",command=self.face_data)
        b2.place(x=439,y=200, width=icon_width, height=icon_height)
        b1_2 = Button(bg_img_label,text="Face Detector",font=("times new roman", 15, "bold"),command=self.face_data, bg="black", fg="white", cursor="hand2")
        b1_2 = Button(bg_img_label,text="Face Detector",font=("times new roman", 15, "bold"), bg="black", fg="white", cursor="hand2")
        b1_2.place(x=439,y=391, width=icon_width, height=50)
        icon3 = Image.open("./media/button_icon/bt_icon3.png")
        icon3=icon3.resize((icon_width, icon_height), Image.LANCZOS)
        self.icon3 = ImageTk.PhotoImage(icon3)
        b3 = Button(bg_img_label, image=self.icon3,command=self.attendence_data, cursor="hand2")
        b3.place(x=810,y=200, width=icon_width, height=icon_height)
        b1_3 = Button(bg_img_label,text="Attendance System",command=self.attendence_data,font=("times new roman", 15, "bold"), bg="black", fg="white", cursor="hand2")
        b1_3.place(x=810,y=391, width=icon_width, height=50)
        icon4 = Image.open("./media/button_icon/bt_icon4.png")
        icon4=icon4.resize((icon_width, icon_height), Image.LANCZOS)
        self.icon4 = ImageTk.PhotoImage(icon4)
        b4 = Button(bg_img_label, image=self.icon4, command=self.help , cursor="hand2")
        b4.place(x=1181,y=200, width=icon_width, height=icon_height)
        b1_4 = Button(bg_img_label,text="Help Center",font=("times new roman", 15, "bold"), command=self.help , bg="black", fg="white", cursor="hand2")
        b1_4.place(x=1181,y=391, width=icon_width, height=50)
        icon5 = Image.open("./media/button_icon/bt_icon5.png")
        icon5 =icon5.resize((icon_width, icon_height), Image.LANCZOS)
        self.icon5 = ImageTk.PhotoImage(icon5)
        b5 = Button(bg_img_label, image=self.icon5, cursor="hand2",command=self.train_data)
        b5.place(x=68,y=498, width=icon_width, height=icon_height)
        b1_5 = Button(bg_img_label,text="Train Model",command=self.train_data,font=("times new roman", 15, "bold"), bg="black", fg="white", cursor="hand2")
        b1_5.place(x=68,y=689, width=icon_width, height=50)
        icon6 = Image.open("./media/button_icon/bt_icon6.png")
        icon6=icon6.resize((icon_width, icon_height), Image.LANCZOS)
        self.icon6 = ImageTk.PhotoImage(icon6)
        b6 = Button(bg_img_label, image=self.icon6, cursor="hand2",command=self.open_images)
        b6.place(x=439,y=498, width=icon_width, height=icon_height)
        b1_6 = Button(bg_img_label,text="Image Gallery",font=("times new roman", 15, "bold"),command=self.open_images, bg="black", fg="white", cursor="hand2")
        b1_6.place(x=439,y=689, width=icon_width, height=50)
        icon7 = Image.open("./media/button_icon/bt_icon7.png")
        icon7=icon7.resize((icon_width, icon_height), Image.LANCZOS)
        self.icon7 = ImageTk.PhotoImage(icon7)
        b7 = Button(bg_img_label, image=self.icon7, command=self.dev_data, cursor="hand2")
        b7.place(x=810,y=498, width=icon_width, height=icon_height)
        b1_7 = Button(bg_img_label,text="About Developer", command=self.dev_data,font=("times new roman", 15, "bold"), bg="black", fg="white", cursor="hand2")
        b1_7.place(x=810,y=689, width=icon_width, height=50)
        icon8 = Image.open("./media/button_icon/bt_icon8.png")
        icon8=icon8.resize((icon_width, icon_height), Image.LANCZOS)
        self.icon8 = ImageTk.PhotoImage(icon8)
        b8 = Button(bg_img_label, image=self.icon8,command=self.iExit, cursor="hand2")
        b8.place(x=1181,y=498, width=icon_width, height=icon_height)
        b1_8 = Button(bg_img_label,text="EXIT",font=("times new roman", 15, "bold"),command=self.iExit, bg="black", fg="white", cursor="hand2")
        b1_8.place(x=1181,y=689, width=icon_width, height=50)
        self.root.resizable(True, True)
    def open_images(self):
        os.startfile("data")
    def student_details(self):
        self.new_window = Toplevel(master=self.root)
        self.app = Student(self.new_window,self.width,self.height)
    def train_data(self): 
        self.new_window = Toplevel(master=self.root)
        self.app = Train(self.new_window,self.width,self.height)
    def face_data(self): 
        self.new_window = Toplevel(master=self.root)
        self.app = Face_Recognition(self.new_window,self.width,self.height)
    def attendence_data(self): 
        self.new_window = Toplevel(master=self.root)
        self.app = Attendence(self.new_window,self.width,self.height)
    def dev_data(self): 
        self.new_window = Toplevel(master=self.root)
        self.app = Developer(self.new_window,self.width,self.height)
    def help(self):
        self.new_window = Toplevel(master=self.root)
        self.app = Help(self.new_window,self.width,self.height)
    def iExit(self):
        self.iExit = tkinter.messagebox.askyesno("Face Recognition","Are you sure exit",parent=self.root)
        if self.iExit > 0:
            self.root.destroy()
        else:
            return 
fullscreen = False
def toggle_fullscreen(event=None):
    global fullscreen
    fullscreen = not fullscreen
    root.attributes('-fullscreen', fullscreen)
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
    app = Face_Recognition_System(root, screen_width, screen_height)
    print(screen_width, screen_height)
    root.mainloop()