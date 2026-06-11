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
import os 
import csv 
from tkinter import filedialog
def on_combo_select(event):
    event.widget.selection_clear()      
mydata = []
class Attendence:    
    def __init__(self, root, width, height):
        self.root = root
        self.root.resizable(True, True)
        self.root.title("Student Attendance System with Face Recognition")
        self.root.iconbitmap("./media/icon /icon.ico")
        self.var_atten_id= StringVar()
        self.var_atten_roll= StringVar()
        self.var_atten_name = StringVar()
        self.var_atten_dep= StringVar()
        self.var_atten_time= StringVar()
        self.var_atten_date= StringVar()
        self.var_atten_attendence= StringVar()
        self.width = width - 30
        self.height = height - 100
        self.root.geometry(f"{self.width}x{self.height}+10+10")
        title_width = self.width
        title_height = 45
        title_x = 0
        title_y = 0
        title_label = Label(self.root, text="FACE RECOGNITION", font=("times new roman", 35, "bold"), bg="#fceade", fg="#151f5c")
        title_label.place(x=title_x,y=title_y,width=title_width,height=title_height)
        banner_width = self.width
        banner_height = 100
        img_1 = Image.open("./media/main_menu_images/image.jpg")
        img_1 = img_1.resize((banner_width, banner_height), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img_1)
        f_1b1=Label(self.root, image=self.photoimg)
        f_1b1.place(x=0, y=0, width=banner_width, height=banner_height)
        title_width = self.width
        title_height = 45
        title_x = 0
        title_y = 105
        title_label = Label(self.root, text="ATTENDANCE MANAGEMENT SYSTEM", font=("times new roman", 35, "bold"), bg="#fceade", fg="#151f5c")
        title_label.place(x=title_x,y=title_y,width=title_width,height=title_height)
        main_frame_y = title_y + title_height
        main_frame_height = self.height - main_frame_y
        main_frame = Frame(self.root, bd=2, bg="")
        main_frame.place(x=0, y=main_frame_y , width=1506, height=main_frame_height )
        bg_img = Image.open("./media/main_menu_images/bg.jpg") 
        bg_img = bg_img.resize((self.width, self.height), Image.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(bg_img)
        bg_img_label=Label(main_frame, image=self.bg_img)
        bg_img_label.place(x=0, y=0,width=self.width, height=self.height)
        lf_width = 743
        lf_height = 600
        lf_x = 5
        lf_y = 10
        left_frame = LabelFrame(master=main_frame, bd=2,relief=RIDGE, text="Student Attendence Details", font=("times new roman", 15), bg="#fed3bd", fg="black")
        left_frame.place(x=lf_x,y=lf_y,width=lf_width,height=lf_height)
        img_left = Image.open("./media/main_menu_images/stu.jpg")
        img_left = img_left.resize((725,120),Image.LANCZOS)        
        self.photo_image_left = ImageTk.PhotoImage(img_left)
        label1 = Label(left_frame, image = self.photo_image_left)
        label1.place(x=5,y=0,width=725,height=120)
        left_inside_frame = Frame(left_frame, bd=2, bg="#fed3bd", relief=RIDGE)
        left_inside_frame.place(x=5, y=130 , width=728, height=430 ) 
        attendence_label = Label(left_inside_frame, text="Attendence ID :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        attendence_label.grid(row=0,column=0,padx=5,pady=(10,3),sticky=W)
        attendence_entry = ttk.Entry(left_inside_frame,textvariable=self.var_atten_id , font=("times new roman", 14, "bold"), width=15)
        attendence_entry.grid(row=0,column=1, padx=0,pady=(10,3),sticky=W)
        roll_no_label = Label(left_inside_frame, text="Roll No:", bg="#fed3bd",font=("times new roman", 14, "bold"))
        roll_no_label.grid(row=0,column=2,padx=0,pady=(5,3),sticky=W)
        roll_no_entry = ttk.Entry(left_inside_frame,textvariable=self.var_atten_roll , font=("times new roman", 14, "bold"), width=15)
        roll_no_entry.grid(row=0,column=3, padx=0,pady=(5,3),sticky=W)
        studentName_label = Label(left_inside_frame, text="Student Name :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        studentName_label.grid(row=1,column=0,padx=5,pady=(10,3),sticky=W)
        studentName_entry = ttk.Entry(left_inside_frame ,textvariable=self.var_atten_name , font=("times new roman", 14, "bold"), width=15)
        studentName_entry.grid(row=1,column=1, padx=0,pady=(10,3),sticky=W)
        department_label = Label(left_inside_frame, text="Department Name :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        department_label.grid(row=1,column=2,padx=0,pady=(5,3),sticky=W)
        department_entry = ttk.Entry(left_inside_frame ,text=self.var_atten_dep  , font=("times new roman", 14, "bold"), width=15)
        department_entry.grid(row=1,column=3, padx=0,pady=(5,3),sticky=W)
        time_label = Label(left_inside_frame, text="Time :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        time_label.grid(row=2,column=0,padx=5,pady=(10,3),sticky=W)
        time_entry = ttk.Entry(left_inside_frame ,textvariable=self.var_atten_time , font=("times new roman", 14, "bold"), width=15)
        time_entry.grid(row=2,column=1, padx=0,pady=(10,3),sticky=W)
        date_label = Label(left_inside_frame, text="Date :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        date_label.grid(row=2,column=2,padx=0,pady=(5,3),sticky=W)
        date_entry = ttk.Entry(left_inside_frame ,textvariable=self.var_atten_date , font=("times new roman", 14, "bold"), width=15)
        date_entry.grid(row=2,column=3, padx=0,pady=(5,3),sticky=W)
        status_label = Label(left_inside_frame,text="Attendence Status :",font=("times new roman", 14, "bold"), bg="#fed3bd")
        status_label.grid(row=3, column=0, padx=5, pady=(10,3) , sticky=W)     
        status_combo = ttk.Combobox(left_inside_frame,textvariable=self.var_atten_attendence , font=("times new roman", 14, "bold"), width=15, state="readonly") 
        status_combo["values"] = ("status", "Present", "Absent")
        status_combo.current(0) 
        status_combo.grid(row=3, column=1, padx=0, pady=(10,3), sticky=W)
        btn_frame = Frame(master=left_inside_frame, bd=2,relief=RIDGE, bg="#fed3bd")
        btn_frame.place(x=1,y=360,width=720,height=40)
        save_btn = customtkinter.CTkButton(
            master=btn_frame,
            text="Import CSV",
            command=self.inputCsv,
            corner_radius=15,
            fg_color="#ed9d76",
            hover_color="#fed3bd",
            text_color="black",
            border_width=1,
            border_color="black",
            font=("times new roman", 15, "bold"),
            width=165 ,
        )
        save_btn.grid(row=0, column=0, padx=(10,5),pady=5)
        update_btn = customtkinter.CTkButton(
            master=btn_frame,
            text="Export CSV",
            corner_radius=15,
            command=self.exportCsv,
            fg_color="#ed9d76",
            hover_color="#fed3bd",
            text_color="black",
            border_width=1,                 
            border_color="black",          
            font=("times new roman", 15, "bold"),
            width=165 , 
        )
        update_btn.grid(row=0, column=1, padx=5)
        delete_btn = customtkinter.CTkButton(
            master=btn_frame,
            text="Update",
            corner_radius=15,
            fg_color="#ed9d76",
            hover_color="#fed3bd",
            text_color="black",
            border_width=1,                 
            border_color="black",          
            font=("times new roman", 15, "bold"),
            width=165 , 
        )
        delete_btn.grid(row=0, column=2, padx=5)
        reset_btn = customtkinter.CTkButton(
            master=btn_frame,
            text="Reset",
            corner_radius=15,
            command=self.reset,
            fg_color="#ed9d76",
            hover_color="#fed3bd",
            text_color="black",
            border_width=1,                 
            border_color="black",          
            font=("times new roman", 15, "bold"),
            width=165 , 
        )
        reset_btn.grid(row=0, column=3, padx=5)
        rf_width = 743
        rf_height = 600      
        rf_x = 755
        rf_y = 10
        right_frame = LabelFrame(master=main_frame, bd=2,relief=RIDGE, text="Attendance Details", font=("times new roman", 15), bg="#fed3bd", fg="black")
        right_frame.place(x=rf_x,y=rf_y,width=rf_width,height=rf_height)
        table_frame = Frame(master=right_frame, bd=2,relief=RIDGE, bg="#fed3bd")
        table_frame.place(x=5,y=5,width=730,height=550)
        scoll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scoll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)
        self.AttendenceReportTable = ttk.Treeview(table_frame,column=("id","roll","name","department","time","date","attendence"),xscrollcommand=scoll_x.set,yscrollcommand=scoll_y.set)
        scoll_x.pack(side=BOTTOM,fill=X)
        scoll_y.pack(side=RIGHT,fill=Y)
        scoll_x.config(command=self.AttendenceReportTable.xview)
        scoll_y.config(command=self.AttendenceReportTable.yview)
        self.AttendenceReportTable.heading("id",text="Attendence ID")
        self.AttendenceReportTable.heading("roll",text="Roll")
        self.AttendenceReportTable.heading("name",text="Name")
        self.AttendenceReportTable.heading("department",text="Department")
        self.AttendenceReportTable.heading("time",text="Time")
        self.AttendenceReportTable.heading("date",text="Date")
        self.AttendenceReportTable.heading("attendence",text="Attendence")
        self.AttendenceReportTable["show"]="headings"
        self.AttendenceReportTable.column("id",width=100)
        self.AttendenceReportTable.column("roll",width=100)
        self.AttendenceReportTable.column("name",width=100)
        self.AttendenceReportTable.column("department",width=100)
        self.AttendenceReportTable.column("time",width=100)
        self.AttendenceReportTable.column("date",width=100)
        self.AttendenceReportTable.column("attendence",width=100)
        self.AttendenceReportTable.pack(fill=BOTH,expand=1)
        self.AttendenceReportTable.bind("<ButtonRelease>",self.get_cursor)
    def fetchData(self, rows):
        self.AttendenceReportTable.delete(*self.AttendenceReportTable.get_children())
        for i in rows:
            self.AttendenceReportTable.insert("",END,values=i)
    def inputCsv(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File","*.csv"),("All File","*.*")),parent=self.root)
        with open(fln) as myfile:
            csvread = csv.reader(myfile, delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetchData(mydata)      
    def exportCsv(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data","No data found to export",parent=self.root)
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File","*.csv"),("All File","*.*")),parent=self.root)
            with open(fln,"w",newline="\n") as myfile:
                exp_write = csv.writer(myfile,delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export","Your data exported to "+os.path.basename(fln)+" succesfully")
        except Exception as es:
            messagebox.showerror("Error",f"Due to: {str(es)}", parent=self.root)
    def get_cursor(self, event=""):
        cursor_row = self.AttendenceReportTable.focus()
        content=self.AttendenceReportTable.item(cursor_row)
        rows=content['values']
        self.var_atten_id.set(rows[0])
        self.var_atten_roll.set(rows[1])
        self.var_atten_name.set(rows[2])
        self.var_atten_dep.set(rows[3])
        self.var_atten_time.set(rows[4])
        self.var_atten_date.set(rows[5])
        self.var_atten_attendence.set(rows[6])
    def reset(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendence.set("")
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
    print(screen_width, screen_height)
    obj = Attendence(root, screen_width, screen_height)
    root.mainloop()