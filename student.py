from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector as sql
import customtkinter
import cv2
import os
from dotenv import load_dotenv
load_dotenv()
def on_combo_select(event):
    event.widget.selection_clear()
class Student:
    def __init__(self, root, width, height):
        self.root = root
        self.root.resizable(True, True)
        self.root.title("Student Attendance System with Face Recognition")
        self.width = width - 30
        self.height = height - 100
        self.root.geometry(f"{self.width}x{self.height}+10+10")
        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_semester = StringVar()
        self.var_std_id = StringVar()
        self.var_std_name = StringVar()
        self.var_div = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_email = StringVar()
        self.var_phone = StringVar()
        self.var_address = StringVar()
        self.var_teacher = StringVar()
        self.var_radio1=StringVar(value="Yes")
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
        title_label = Label(self.root, text="STUDENT MANAGEMENT SYSTEM", font=("times new roman", 35, "bold"), bg="#fceade", fg="#151f5c")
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
        left_frame = LabelFrame(master=main_frame, bd=2,relief=RIDGE, text="Student Details", font=("times new roman", 15), bg="#fed3bd", fg="black")
        left_frame.place(x=lf_x,y=lf_y,width=lf_width,height=lf_height)
        img_left = Image.open("./media/main_menu_images/stu.jpg")
        img_left = img_left.resize((725,120),Image.LANCZOS)        
        self.photo_image_left = ImageTk.PhotoImage(img_left)
        label1 = Label(left_frame, image = self.photo_image_left)
        label1.place(x=5,y=0,width=725,height=120)
        current_course_frame = LabelFrame(master=left_frame, bd=2,relief=RIDGE, text="Current Course Information", font=("times new roman", 15), bg="#fed3bd", fg="black")
        current_course_frame.place(x=5,y=120,width=725,height=105)
        dep_label = Label(current_course_frame,text="Department",font=("times new roman", 14, "bold"), bg="#fed3bd")
        dep_label.grid(row=0, column=0, padx=10, sticky=W)
        dep_combo = ttk.Combobox(current_course_frame,textvariable=self.var_dep , font=("times new roman", 14, "bold"), width=17, state="readonly")
        dep_combo["values"] = ("Select Department", "Computer", "Civil","Mechanical","Chemical")
        dep_combo.current(0)
        dep_combo.grid(row=0, column=1, padx=(10,0), pady=(5,0), sticky=W)
        course_label = Label(current_course_frame,text="Course",font=("times new roman", 14, "bold"), bg="#fed3bd")
        course_label.grid(row=0, column=2, padx=(25,10), sticky=W) 
        course_combo = ttk.Combobox(current_course_frame,textvariable=self.var_course , font=("times new roman", 14, "bold"), width=17, state="readonly")
        course_combo["values"] = ("Select Course", "CS", "IT","CSE", "ML")
        course_combo.current(0) 
        course_combo.grid(row=0, column=3, padx=0, pady=(0,5), sticky=W) 
        year_label = Label(current_course_frame,text="Year",font=("times new roman", 14, "bold"), bg="#fed3bd")
        year_label.grid(row=1, column=0, padx=10, sticky=W) 
        year_combo = ttk.Combobox(current_course_frame,textvariable=self.var_year , font=("times new roman", 14, "bold"), width=17, state="readonly")
        year_combo["values"] = ("Select Year", "2020-21", "2021-22","2022-23", "2023-24")
        year_combo.current(0) 
        year_combo.grid(row=1, column=1, padx=(10,0), pady=(5,0), sticky=W) 
        semester_label = Label(current_course_frame,text="Semester",font=("times new roman", 14, "bold"), bg="#fed3bd")
        semester_label.grid(row=1, column=2, padx=(25,10), sticky=W) 
        semester_combo = ttk.Combobox(current_course_frame,textvariable=self.var_semester , font=("times new roman", 14, "bold"), width=17, state="readonly")
        semester_combo["values"] = ("Select Semester", "Semester - 1", "Semester - 2","Semester - 3", "Semester - 4")
        semester_combo.current(0) 
        semester_combo.grid(row=1, column=3, padx=0, pady=(0,5), sticky=W) 
        dep_combo.bind("<<ComboboxSelected>>", on_combo_select)
        course_combo.bind("<<ComboboxSelected>>", on_combo_select)
        year_combo.bind("<<ComboboxSelected>>", on_combo_select)
        semester_combo.bind("<<ComboboxSelected>>", on_combo_select)
        class_student_frame = LabelFrame(master=left_frame, bd=2,relief=RIDGE, text="Class Student Information", font=("times new roman", 15), bg="#fed3bd", fg="black")
        class_student_frame.place(x=5,y=225,width=725,height=340)
        studentId_label = Label(class_student_frame, text="Student ID :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        studentId_label.grid(row=0,column=0,padx=5,pady=(15,3),sticky=W)
        studentId_entry = ttk.Entry(class_student_frame,textvariable=self.var_std_id , font=("times new roman", 14, "bold"), width=17)
        studentId_entry.grid(row=0,column=1, padx=5,pady=(15,3),sticky=W)
        studentName_label = Label(class_student_frame, text="Student Name :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        studentName_label.grid(row=0,column=2,padx=5,pady=(15,3),sticky=W)
        studentName_entry = ttk.Entry(class_student_frame,textvariable=self.var_std_name , font=("times new roman", 14, "bold"), width=17)
        studentName_entry.grid(row=0,column=3, padx=5,pady=(15,3),sticky=W)
        class_div_label = Label(class_student_frame, text="Class Division :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        class_div_label.grid(row=1,column=0,padx=5,pady=3,sticky=W)
        div_combo = ttk.Combobox(class_student_frame,textvariable=self.var_div , font=("times new roman", 13, "bold"), width=17, state="readonly")
        div_combo["values"] = ("Select Division", "A", "B","C")
        div_combo.current(0) 
        div_combo.grid(row=1, column=1, padx=5, pady=3, sticky=W)   
        div_combo.bind("<<ComboboxSelected>>", on_combo_select)
        roll_no_label = Label(class_student_frame, text="Roll No:", bg="#fed3bd",font=("times new roman", 14, "bold"))
        roll_no_label.grid(row=1,column=2,padx=5,pady=3,sticky=W)
        roll_no_entry = ttk.Entry(class_student_frame,textvariable=self.var_roll , font=("times new roman", 14, "bold"), width=17)
        roll_no_entry.grid(row=1,column=3, padx=5,pady=3,sticky=W)
        gender_label = Label(class_student_frame, text="Gender :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        gender_label.grid(row=2,column=0,padx=5,pady=3,sticky=W)
        gender_combo = ttk.Combobox(class_student_frame,textvariable=self.var_gender , font=("times new roman", 13, "bold"), width=17, state="readonly")
        gender_combo["values"] = ("Select Gender", "male", "female","other")
        gender_combo.current(0) 
        gender_combo.grid(row=2, column=1, padx=5, pady=3, sticky=W) 
        gender_combo.bind("<<ComboboxSelected>>", on_combo_select)
        dob_label = Label(class_student_frame, text="DOB :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        dob_label.grid(row=2,column=2,padx=5,pady=3,sticky=W)
        self.dob_entry = ttk.Entry(class_student_frame,textvariable=self.var_dob  , font=("times new roman", 14, "bold"), width=17)  
        self.dob_entry.insert(0, "DD-MM-YYYY")
        self.dob_entry.grid(row=2, column=3, padx=(5, 0), pady=3, sticky="w")
        self.dob_entry.bind('<FocusIn>', self.on_entry_click)
        self.dob_entry.bind('<FocusOut>', self.on_focusout)
        email_label = Label(class_student_frame, text="Email :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        email_label.grid(row=3,column=0,padx=5,pady=3,sticky=W)
        email_entry = ttk.Entry(class_student_frame,textvariable=self.var_email , font=("times new roman", 14, "bold"), width=17)
        email_entry.grid(row=3,column=1, padx=5,pady=3,sticky=W)
        phone_label = Label(class_student_frame, text="Phone No :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        phone_label.grid(row=3,column=2,padx=5,pady=3,sticky=W)    
        phone_entry = ttk.Entry(class_student_frame,textvariable=self.var_phone , font=("times new roman", 14, "bold"), width=17)
        phone_entry.grid(row=3,column=3, padx=5,pady=3,sticky=W)
        address_label = Label(class_student_frame, text="Address :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        address_label.grid(row=4,column=0,padx=5,pady=3,sticky=W)
        address_entry = ttk.Entry(class_student_frame,textvariable=self.var_address , font=("times new roman", 14, "bold"), width=17)
        address_entry.grid(row=4,column=1, padx=5,pady=3,sticky=W)
        teacher_label = Label(class_student_frame, text="Teacher Name :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        teacher_label.grid(row=4,column=2,padx=5,pady=3,sticky=W)
        teacher_entry = ttk.Entry(class_student_frame,textvariable=self.var_teacher , font=("times new roman", 14, "bold"), width=17)
        teacher_entry.grid(row=4,column=3, padx=5,pady=3,sticky=W)    
        radio_btn_frame = Frame(master=class_student_frame,relief=RIDGE, bg="#fed3bd")
        radio_btn_frame.place(x=5,y=185,width=700,height=40)
        radiobtn1 = ttk.Radiobutton(
            radio_btn_frame,
            text="Take Photo Sample",
            value="Yes",
            variable=self.var_radio1,
            style="TRadiobutton"
        )
        radiobtn1.grid(row=0, column=0, padx=5, pady=5, sticky=W)
        radiobtn2 = ttk.Radiobutton(
            radio_btn_frame,
            text="Do not Take Photo Sample",
            value="No",
            variable=self.var_radio1,
            style="TRadiobutton"
        )
        radiobtn2.grid(row=0, column=1, padx=20, pady=5, sticky=W)       
        btn_frame = Frame(master=class_student_frame, bd=2,relief=RIDGE, bg="#fed3bd")
        btn_frame.place(x=00,y=230,width=720,height=40)
        save_btn = customtkinter.CTkButton(
            master=btn_frame,
            text="Save",
            command=self.add_data,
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
            text="Update",
            corner_radius=15,
            command=self.update_data,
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
            text="Delete",
            corner_radius=15,
            command=self.delete_data,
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
            command=self.reset_data,
            fg_color="#ed9d76",
            hover_color="#fed3bd",
            text_color="black",
            border_width=1,                 
            border_color="black",          
            font=("times new roman", 15, "bold"),
            width=165 , 
        )
        reset_btn.grid(row=0, column=3, padx=5)
        btn_frame2 = Frame(master=class_student_frame, bd=2,relief=RIDGE, bg="#fed3bd")
        btn_frame2.place(x=00,y=270,width=720,height=40)
        take_photo_btn = customtkinter.CTkButton(
            master=btn_frame2,
            text="Take Photo Sample",
            command=self.generate_dataset,
            corner_radius=15,
            fg_color="#ed9d76",
            hover_color="#fed3bd",
            text_color="black",
            border_width=1,
            border_color="black",
            font=("times new roman", 15, "bold"),
            width=337
        )
        take_photo_btn.grid(row=0, column=0, padx=(10,5),pady=5)
        update_photo_btn = customtkinter.CTkButton(
            master=btn_frame2,
            text="Update Photo Sample",
            corner_radius=15,
            fg_color="#ed9d76",
            hover_color="#fed3bd",
            text_color="black",          
            border_width=1,               
            border_color="black",       
            font=("times new roman", 15, "bold"),
            width=337    
        )
        update_photo_btn.grid(row=0, column=1, padx=(10,5),pady=5)
        rf_width = 743
        rf_height = 600      
        rf_x = 755
        rf_y = 10
        right_frame = LabelFrame(master=main_frame, bd=2,relief=RIDGE, text="Student Details", font=("times new roman", 15), bg="#fed3bd", fg="black")
        right_frame.place(x=rf_x,y=rf_y,width=rf_width,height=rf_height)
        img_right = Image.open("./media/main_menu_images/stu2.jpg")
        img_right = img_right.resize((730,120),Image.LANCZOS)        
        self.photo_image_right = ImageTk.PhotoImage(img_right)
        label2 = Label(right_frame, image = self.photo_image_right)
        label2.place(x=10,y=0,width=720,height=115)
        Search_frame = LabelFrame(master=right_frame, bd=2,relief=RIDGE, text="Search System", font=("times new roman", 15), bg="#fed3bd", fg="black")
        Search_frame.place(x=5,y=120,width=725,height=70)
        search_label = Label(Search_frame, text="Search By :", bg="#fed3bd",font=("times new roman", 14, "bold"))
        search_label.grid(row=0,column=0,padx=5,pady=3,sticky=W)    
        search_combo = ttk.Combobox(Search_frame, font=("times new roman", 14, "bold"), width=15, state="readonly")
        search_combo["values"] = ("Select", "Roll_No", "Phone_No")
        search_combo.current(0) 
        search_combo.grid(row=0, column=1, padx=(5,2), pady=5, sticky=W) 
        search_entry = ttk.Entry(Search_frame, font=("times new roman", 16, "bold"), width=15)
        search_entry.grid(row=0,column=2, padx=5,pady=3,sticky=W)
        search_btn = customtkinter.CTkButton(
            master=Search_frame,
            text="Search",
            corner_radius=15,
            fg_color="#ed9d76",
            hover_color="#fed3bd",
            text_color="black",
            border_width=1,
            border_color="black",
            font=("times new roman", 13, "bold"),
            width=120,
            height=30
        )
        search_btn.grid(row=0, column=3, padx=3, pady=2, sticky=E)
        showAll_btn = customtkinter.CTkButton(
            master=Search_frame,
            text="Show All",
            corner_radius=15,
            fg_color="#ed9d76",
            hover_color="#fed3bd",
            text_color="black",         
            border_width=1,
            border_color="black",
            font=("times new roman", 13, "bold"),
            width=120,
            height=30
        )
        showAll_btn.grid(row=0, column=4, padx=3, pady=2, sticky=E)
        table_frame = Frame(master=right_frame, bd=2,relief=RIDGE, bg="#fed3bd")
        table_frame.place(x=5,y=195,width=725,height=370)
        scroll_x = ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame,orient=VERTICAL)
        self.student_table = ttk.Treeview(table_frame, column=("dep","course","year","sem","id","name","div","roll","gender","dob","email","phone","address","teacher","photo"),xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT,  fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)
        self.student_table.heading("dep",       text="Department")
        self.student_table.heading("course",    text="Course")
        self.student_table.heading("year",      text="Year")
        self.student_table.heading("sem",      text="Semester")
        self.student_table.heading("id",        text="StudentId")
        self.student_table.heading("name",      text="Name")
        self.student_table.heading("div",       text="Division")
        self.student_table.heading("roll",      text="Roll")
        self.student_table.heading("gender",    text="Gender")
        self.student_table.heading("dob",       text="DOB")
        self.student_table.heading("email",     text="E-mail")
        self.student_table.heading("phone",     text="Phone")
        self.student_table.heading("address",   text="Address")
        self.student_table.heading("teacher",    text="Teacher")
        self.student_table.heading("photo",     text="Photo")
        self.student_table['show'] = "headings"
        self.student_table.column("dep",     width=100, anchor=E)
        self.student_table.column("course",  width=100, anchor=E)
        self.student_table.column("year",    width=100, anchor=E)
        self.student_table.column("sem",     width=100, anchor=E)
        self.student_table.column("id",      width=100, anchor=E)
        self.student_table.column("name",    width=100, anchor=E)
        self.student_table.column("div",     width=100, anchor=E)
        self.student_table.column("roll",    width=100, anchor=E)
        self.student_table.column("gender",  width=100, anchor=E)
        self.student_table.column("dob",     width=100, anchor=E)
        self.student_table.column("email",   width=100, anchor=E)
        self.student_table.column("phone",   width=100, anchor=E)
        self.student_table.column("address", width=100, anchor=E)
        self.student_table.column("teacher", width=100, anchor=E)
        self.student_table.column("photo",   width=100, anchor=E)
        self.student_table.pack(fill=BOTH,expand=1)
        self.student_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()
    def add_data(self):
        if self.var_dep.get() == "Select Department" or self.var_course.get() == "Select Course" or  self.var_year.get() == "Select Year" or self.var_semester.get() == "Select Semester"  or self.var_std_id.get() == "" or self.var_std_name.get() == "" or self.var_div.get() == "Select Division" or self.var_roll.get() == "" or self.var_gender.get() == "Select Gender" or self.var_dob.get() == "" or self.var_email.get() == "" or self.var_phone.get() == "" or self.var_address.get() == "" or self.var_teacher.get() == "" :
            messagebox.showerror("Error","All fields are required", parent=self.root)
        else :
            try :
                conn = sql.connect(host=os.getenv("DB_HOST"), user=os.getenv("DB_USER"), passwd=os.getenv("DB_PASSWORD"), database=os.getenv("DB_NAME"))
                my_cursor = conn.cursor()
                my_cursor.execute(
                    "INSERT INTO student (dep, course, year, semester, student_id, name, division, roll, gender, dob, email, phone, address, teacher, photosample) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
                    (
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_std_id.get(),
                        self.var_std_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get()
                    )
                )
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Student details has been added Successfully", parent=self.root)
            except Exception as exp:
                messagebox.showerror("Error",f"Due To: {str(exp)}", parent=self.root)
    def fetch_data(self):
        conn = sql.connect(host=os.getenv("DB_HOST"), user=os.getenv("DB_USER"), passwd=os.getenv("DB_PASSWORD"), database=os.getenv("DB_NAME"))
        my_cursor = conn.cursor()
        my_cursor.execute("SELECT * FROM student")
        data = my_cursor.fetchall() 
        if (len != 0) :
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END,values=i)
            conn.commit()
        conn.close()
    def get_cursor(self, event=""):
        cursor_focus = self.student_table.focus() 
        content = self.student_table.item(cursor_focus)
        data = content["values"]
        self.var_dep.set(data[0])
        self.var_course.set(data[1])
        self.var_year.set(data[2])
        self.var_semester.set(data[3])
        self.var_std_id.set(data[4])
        self.var_std_name.set(data[5])
        self.var_div.set(data[6])
        self.var_roll.set(data[7])
        self.var_gender.set(data[8])
        self.var_dob.set(data[9])
        self.var_email.set(data[10])
        self.var_phone.set(data[11])
        self.var_address.set(data[12])
        self.var_teacher.set(data[13])
        self.var_radio1.set(data[14])
        conn = sql.connect(host=os.getenv("DB_HOST"), user=os.getenv("DB_USER"), passwd=os.getenv("DB_PASSWORD"), database=os.getenv("DB_NAME"))
        my_cursor = conn.cursor()
    def on_entry_click(self, event):
        if self.dob_entry.get() == "DD-MM-YYYY":
            self.dob_entry.delete(0, "end")
    def on_focusout(self, event):
        if self.dob_entry.get() == "":
            self.dob_entry.insert(0, "DD-MM-YYYY")
    def update_data(self):
        if self.var_std_id.get() == "":
            messagebox.showerror("Error","Student id must be required", parent=self.root)
        else :
            try:
                Update = messagebox.askyesno("Update","Do you want to update this student details", parent=self.root)
                if Update > 0 :
                    conn = sql.connect(host=os.getenv("DB_HOST"), user=os.getenv("DB_USER"), passwd=os.getenv("DB_PASSWORD"), database=os.getenv("DB_NAME"))
                    my_cursor = conn.cursor()
                    my_cursor.execute(
                        """
                        UPDATE student SET dep=%s, course=%s, year=%s, semester=%s, 
                        name=%s, division=%s, roll=%s, gender=%s, dob=%s, email=%s, 
                        phone=%s, address=%s, teacher=%s, photosample=%s 
                        WHERE student_id=%s
                    """, (
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_std_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get(),
                        self.var_std_id.get()
                    ))
                else :
                    if not Update:
                        return
                messagebox.showinfo("Success","Student details successfully updated", parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()
            except Exception as exp:
                messagebox.showerror("Error",f"Update error: {exp}")    
    def delete_data(self):
        if self.var_std_id.get() == "":
            messagebox.showerror("Error","Student id must be required", parent=self.root)
        else:
            try:
                delete = messagebox.askyesno("Student Delete Page", "Do you want to delelte this student", parent=self.root)
                if delete > 0:
                    conn = sql.connect(host=os.getenv("DB_HOST"), user=os.getenv("DB_USER"), passwd=os.getenv("DB_PASSWORD"), database=os.getenv("DB_NAME"))
                    my_cursor = conn.cursor()
                    sql_stmt = "delete from student where Student_id=%s"
                    val = (self.var_std_id.get(),)
                    my_cursor.execute(sql_stmt,val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Delete", "Successfully deleted student details", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Due to:{str(es)}", parent=self.root)
    def reset_data(self):
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Gender")
        self.var_std_id.set("")
        self.var_std_name.set("")
        self.var_div.set("Select Division")
        self.var_roll.set("")
        self.var_gender.set("Male")
        self.var_dob.set("DD-MM-YYYY")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_address.set("")
        self.var_teacher.set("")
        self.var_radio1.set("")
    def generate_dataset(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error","All fields are required", parent=self.root)
        else:
            try:
                conn = sql.connect(host=os.getenv("DB_HOST"), user=os.getenv("DB_USER"), passwd=os.getenv("DB_PASSWORD"), database=os.getenv("DB_NAME"))
                my_cursor = conn.cursor()
                my_cursor.execute("select * from student")
                myresult = my_cursor.fetchall()
                id = int(self.var_std_id.get()) 
                for x in myresult:
                    id
                my_cursor.execute(
                    """
                        UPDATE student SET dep=%s, course=%s, year=%s, semester=%s, 
                        name=%s, division=%s, roll=%s, gender=%s, dob=%s, email=%s, 
                        phone=%s, address=%s, teacher=%s, photosample=%s 
                        WHERE student_id=%s
                    """, (
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_std_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get(),
                        self.var_std_id.get()
                ))
                conn.commit()
                self.fetch_data()
                self.reset_data()
                conn.close()
                face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
                def face_cropped(img):
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    faces = face_classifier.detectMultiScale(gray, 1.3, 5)
                    for (x,y,w,h) in faces:
                        face_cropped = img[y:y+h, x:x+w]
                        return face_cropped
                img_id = 0
                try:
                    cap = cv2.VideoCapture(0)
                    if not cap.isOpened():
                        raise Exception("Failed to open IP camera stream.")
                    print("[INFO] Connected to IP camera successfully!")
                except Exception as e:
                    print(f"[WARNING] {e}")
                if not cap.isOpened():
                    messagebox.showerror("Error", "Could not access camera.")
                    return
                while True:
                    ret, my_frame = cap.read()
                    face_c = face_cropped(my_frame)
                    if face_c is not None:
                        img_id += 1
                        face = cv2.resize(face_c, (450, 450))
                        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                        file_name_path = "data/user."+str(id)+"."+str(img_id)+".jpg" 
                        cv2.imwrite(file_name_path, face)
                        cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 1, (0,255,0), 2)
                        cv2.imshow("Face Cropper", face)
                        if cv2.waitKey(1) == 13 or int(img_id) == 100:
                            break
                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Result", "Generating datasets completed!", parent=self.root)
            except Exception as exp:
                messagebox.showerror("Error",f"Take photo sample error: {exp}")    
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
    app = Student(root, screen_width, screen_height)
    root.mainloop()