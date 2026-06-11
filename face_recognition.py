from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector as sql
import customtkinter
import cv2
import os
from time import strftime
from datetime import datetime
import numpy as np
from dotenv import load_dotenv
load_dotenv()
def on_combo_select(event):
    event.widget.selection_clear()      
class Face_Recognition:    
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
        title_label = Label(self.root, text="FACE RECOGNITION", font=("times new roman", 35, "bold"), bg="#fceade", fg="#151f5c")
        title_label.place(x=title_x,y=title_y,width=title_width,height=title_height)
        img_top = Image.open("./media/train_window_images/face_recog1.jpeg")
        img_top = img_top.resize((650,800),Image.LANCZOS)        
        self.photo_image_top = ImageTk.PhotoImage(img_top)
        label1 = Label(self.root, image = self.photo_image_top)
        label1.place(x=0,y=45,width=650,height=800)
        img_bottom2 = Image.open("./media/train_window_images/face_recog2.png")
        img_bottom2 = img_bottom2.resize((950,800),Image.LANCZOS)        
        self.photo_image_bottom2 = ImageTk.PhotoImage(img_bottom2)
        label1 = Label(self.root, image = self.photo_image_bottom2)
        label1.place(x=650,y=45,width=950,height=800)
        train_btn = customtkinter.CTkButton(
            master=label1,
            command=self.face_recog,
            text="Face Recognition",
            corner_radius=15,
            fg_color="#ed9d76",
            hover_color="#fed3bd",
            text_color="black",
            border_width=1,                 
            border_color="black",          
            font=("times new roman", 20, "bold"),
            width=250 ,
            height=10
        )
        train_btn.place(x=350,y=650)
    def mark_attendence(self, i, r, n, d):
        with open("data.csv","r+",newline="\n") as f:
            myDataList = f.readlines()
            name_list = []
            for line in myDataList:
                entry = line.split((","))
                name_list.append(entry[0])
            if ((i not in name_list) and (r not in name_list) and (n not in name_list) and (d not in name_list) ):
                now = datetime.now()
                d1=now.strftime("%d/%m/%Y")
                dtString = now.strftime("%H:%M:%S")
                f.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")
    def face_recog(self):
        def draw_boundray(img, classifier, scaleFactor, minNeighbours, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbours)
            coord = []
            for (x,y,w,h) in features:
                cv2.rectangle(img,(x,y),(x+w,y+h), (0,255,0), 3)
                id, predict = clf.predict(gray_image[y:y+h,x:x+w]) 
                confidence = int((100*(1-predict/300)))
                conn = sql.connect(host=os.getenv("DB_HOST"), user=os.getenv("DB_USER"), passwd=os.getenv("DB_PASSWORD"), database=os.getenv("DB_NAME"))
                my_cursor = conn.cursor()
                my_cursor.execute("SELECT name from student where Student_id="+str(id))
                n = my_cursor.fetchone()
                n = "+".join(n)
                my_cursor.execute("SELECT roll from student where Student_id="+str(id))
                r = my_cursor.fetchone()
                r = "+".join(r)
                my_cursor.execute("SELECT dep from student where Student_id="+str(id))
                d = my_cursor.fetchone()
                d = "+".join(d)
                my_cursor.execute("SELECT Student_id from student where Student_id="+str(id))
                i = my_cursor.fetchone()
                i = "+".join(i)
                if confidence > 77:
                    cv2.putText(img, f"ID :{i}",(x,y-75), cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img, f"Roll no. :{r}",(x,y-55), cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img, f"Name :{n}",(x,y-30), cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img, f"Department :{d}",(x,y-5), cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    self.mark_attendence(i,r,n,d)
                else :
                    cv2.rectangle(img,(x,y),(x+w,y+h), (0,0,255), 3)
                    cv2.putText(img, "Unknown Face",(x,y-5), cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                coord = [x,y,w,h]
            return coord
        def recognize(img, clf,faceCascade):
            coord = draw_boundray(img, faceCascade, 1.1,10,(255, 255, 255), "Face", clf)
            return img
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create() 
        clf.read("classifier.xml")
        video_cap = cv2.VideoCapture(0)
        while True:
            ret,img = video_cap.read()
            img = recognize(img,clf, faceCascade)
            cv2.imshow("Welcome to face Recognition",img)
            if cv2.waitKey(1) == 13:
                break
        video_cap.release()
        cv2.destroyAllWindows()
if __name__ == "__main__": 
    root = Tk()
    root.iconbitmap("./media/icon/icon.ico")
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    print(screen_width, screen_height)
    obj = Face_Recognition(root, screen_width, screen_height)
    root.mainloop()