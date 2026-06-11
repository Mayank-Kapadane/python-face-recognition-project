from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector as sql
import customtkinter
import cv2
import os
import numpy as np
def on_combo_select(event):
    event.widget.selection_clear()      
class Train:    
    def __init__(self, root, width, height):
        self.root = root
        self.root.resizable(True, True)
        self.root.title("Student Attendance System with Face Recognition")
        self.width = width - 30
        self.height = height - 100
        self.root.geometry(f"{self.width}x{self.height}+10+10")
        self.root.iconbitmap("./media/icon/icon.ico")
        title_width = self.width
        title_height = 45
        title_x = 0
        title_y = 0
        title_label = Label(self.root, text="TRAIN DATA SET", font=("times new roman", 35, "bold"), bg="#fceade", fg="#151f5c")
        title_label.place(x=title_x,y=title_y,width=title_width,height=title_height)
        img_top = Image.open("./media/train_window_images/image.png")
        img_top = img_top.resize((self.width,250),Image.LANCZOS)        
        self.photo_image_top = ImageTk.PhotoImage(img_top)
        label1 = Label(self.root, image = self.photo_image_top)
        label1.place(x=0,y=45,width=self.width,height=250)
        train_btn = customtkinter.CTkButton(
            master=self.root,
            command=self.train_classifier,
            text="Train Data",
            corner_radius=15,
            fg_color="#ed9d76",
            hover_color="#fed3bd",
            text_color="black",
            border_width=1,                 
            border_color="black",          
            font=("times new roman", 20, "bold"),
            width=self.width - 600 ,
            height=50
        )
        train_btn.place(x=300,y=320)
        img_bottom = Image.open("./media/train_window_images/many_images4.png")
        img_bottom = img_bottom.resize((self.width+15,250),Image.LANCZOS)        
        self.photo_image_bottom = ImageTk.PhotoImage(img_bottom)
        label1 = Label(self.root, image = self.photo_image_bottom)
        label1.place(x=0,y=385,width=self.width+15,height=250)
        img_bottom2 = Image.open("./media/train_window_images/many_images5.png")
        img_bottom2 = img_bottom2.resize((self.width+15,150),Image.LANCZOS)        
        self.photo_image_bottom2 = ImageTk.PhotoImage(img_bottom2)
        label1 = Label(self.root, image = self.photo_image_bottom2)
        label1.place(x=0,y=630,width=self.width+15,height=150)
    def train_classifier(self):
        data_dir = ("data")
        path = [ os.path.join(data_dir,file) for file in os.listdir(data_dir)]
        faces = []
        ids = []
        for image in path:
            img = Image.open(image).convert('L')
            imageNp = np.array(img, 'uint8')
            id = int(os.path.split(image)[1].split(".")[1])
            faces.append(imageNp)
            ids.append(id)
            cv2.imshow("Training",imageNp)
            cv2.waitKey(1) ==13
        ids = np.array(ids)
        clf = cv2.face.LBPHFaceRecognizer_create() 
        clf.train(faces,ids)
        clf.write("classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result","Process of training data is complted!")
if __name__ == "__main__": 
    root = Tk()
    icon_path = os.path.join(os.path.dirname(__file__), "media", "icon", "icon.ico")
    root.iconbitmap(icon_path)
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    print(screen_width, screen_height)
    obj = Train(root, screen_width, screen_height)
    root.mainloop()