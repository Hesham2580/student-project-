import customtkinter as ctk
from tkinter import messagebox
import sqlite3
from datetime import datetime

class StudentManagementSystem:
    def __init__(self):
        # إعداد النافذة الرئيسية
        self.app = ctk.CTk()
        self.app.title("نظام إدارة الطلاب - كلية الحاسبات")
        self.app.geometry("1000x700")
        
        # إعداد مظهر التطبيق
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("dark-blue")
        
        # إنشاء قاعدة البيانات
        self.create_database()
        
        # واجهة المستخدم
        self.setup_ui()
        
    def create_database(self):
        """إنشاء قاعدة البيانات وجدول الطلاب"""
        self.conn = sqlite3.connect('students.db')
        self.cursor = self.conn.cursor()
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS students
                            (id INTEGER PRIMARY KEY AUTOINCREMENT,
                            first_name TEXT,
                            second_name TEXT,
                            last_name TEXT,
                            major TEXT,
                            registration_date TEXT)''')
        self.conn.commit()
    
    def setup_ui(self):
        """تهيئة واجهة المستخدم"""
        # شريط العنوان
        title_label = ctk.CTkLabel(
            master=self.app,
            text="نظام إدارة الطلاب - كلية الحاسبات 🎓",
            text_color="#4FC3F7",
            font=("Arial", 24, "bold")
        )
        title_label.pack(pady=(10, 5))
        
        # إنشاء عنصر التبويبات
        self.tabview = ctk.CTkTabview(self.app)
        self.tabview.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        
        # إضافة التبويبات
        self.tabs = {
            "add": self.tabview.add("إضافة طالب"),
            "edit": self.tabview.add("تعديل طالب"),
            "delete": self.tabview.add("حذف طالب"),
            "search": self.tabview.add("بحث عن طالب"),
            "display": self.tabview.add("عرض الطلاب")
        }
        
        # تهيئة كل تبويب
        self.setup_add_tab()
        self.setup_edit_tab()
        self.setup_delete_tab()
        self.setup_search_tab()
        self.setup_display_tab()
        
        # إضافة تذييل الصفحة
        footer_label = ctk.CTkLabel(
            master=self.app,
            text="© 2025 م \ هشام السعدي - جميع الحقوق محفوظة",
            text_color="gray",
            font=("Arial", 10)
        )
        footer_label.pack(pady=(0, 10))
    
    def setup_add_tab(self):
        """تبويب إضافة طالب جديد"""
        tab = self.tabs["add"]
        
        # إطار للحقول
        form_frame = ctk.CTkFrame(tab)
        form_frame.pack(pady=20, padx=20, fill="both", expand=True)




        
        # حقول الإدخال
        fields = [
            ("الاسم الأول", "fname"),
            ("الاسم الثاني", "sname"),
            ("الاسم الأخير", "lname")            
        ]
        
        self.entries = {}
        for i, (label_text, name) in enumerate(fields):
            ctk.CTkLabel(form_frame, text=label_text + " :", font=("Arial", 14)).grid(
                row=i, column=0, padx=15, pady=(15, 5), sticky="e")
            entry = ctk.CTkEntry(
                form_frame, 
                placeholder_text=f"أدخل {label_text.lower()}",
                font=("Arial", 14),
                height=35
            )
            entry.grid(row=i, column=1, padx=15, pady=(15, 5), sticky="ew")
            self.entries[name] = entry


        
        # قائمة التخصصات
        ctk.CTkLabel(form_frame, text="التخصص :", font=("Arial", 14)).grid(
            row=3, column=0, padx=15, pady=(15, 5), sticky="e")
        self.major_combo = ctk.CTkComboBox(
            form_frame,
            values=["الذكاء الاصطناعي", "علوم الحاسب", "نظم المعلومات", 
                "الأمن السيبراني", "علم البيانات", "تكنولوجيا المعلومات"],
            state="readonly",
            font=("Arial", 14),
            dropdown_font=("Arial", 14),
            height=35
        )
        self.major_combo.grid(row=3, column=1, padx=15, pady=(15, 5), sticky="ew")
        self.major_combo.set("اختر التخصص")
        

        
        # زر الإضافة
        add_btn = ctk.CTkButton(
            form_frame, 
            text="حفظ البيانات", 
            command=self.save_student,
            fg_color="#2E7D32",
            hover_color="#1B5E20",
            font=("Arial", 16, "bold"),
            height=40
        )
        add_btn.grid(row=4, column=0, columnspan=2, pady=(25, 15), sticky="ew")
        
        # جعل الحقول متساوية العرض
        form_frame.grid_columnconfigure(1, weight=1)
        form_frame.grid_rowconfigure(4, weight=1)
    
    def save_student(self):
        """حفظ بيانات الطالب في قاعدة البيانات"""
        try:
            # جمع البيانات
            data = {
                "first_name": self.entries["fname"].get().strip(),
                "second_name": self.entries["sname"].get().strip(),
                "last_name": self.entries["lname"].get().strip(),
                "major": self.major_combo.get(),
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # التحقق من البيانات
            if not all([data["first_name"], data["second_name"], data["last_name"]]):
                raise ValueError("جميع حقول الاسم مطلوبة")
                
            if data["major"] == "اختر التخصص":
                raise ValueError("يجب اختيار التخصص")
            
            # حفظ في قاعدة البيانات
            self.cursor.execute(
                "INSERT INTO students (first_name, second_name, last_name, major, registration_date) VALUES (?, ?, ?, ?, ?)",
                (data["first_name"], data["second_name"], data["last_name"], data["major"], data["date"])
            )
            self.conn.commit()
            
            # عرض رسالة نجاح
            messagebox.showinfo(
                "نجاح", 
                f"تم حفظ بيانات الطالب:\n\n"
                f"الاسم: {data['first_name']} {data['second_name']} {data['last_name']}\n"
                f"التخصص: {data['major']}\n"
                f"تاريخ التسجيل: {data['date']}"
            )
            
            # مسح الحقول
            for entry in self.entries.values():
                entry.delete(0, "end")
            self.major_combo.set("اختر التخصص")
            
        except ValueError as e:
            messagebox.showerror("خطأ في الإدخال", str(e))
        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ غير متوقع: {str(e)}")
    
    def setup_edit_tab(self):
        """تبويب تعديل بيانات الطالب"""
        tab = self.tabs["edit"]
        
        # إطار للحقول
        form_frame = ctk.CTkFrame(tab)
        form_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # حقل البحث
        ctk.CTkLabel(form_frame, text="رقم الطالب:", font=("Arial", 14)).grid(
            row=0, column=0, padx=15, pady=(10, 15), sticky="e")
        self.edit_id_entry = ctk.CTkEntry(
            form_frame, 
            placeholder_text="أدخل رقم الطالب",
            font=("Arial", 14),
            height=35
        )
        self.edit_id_entry.grid(row=0, column=1, padx=15, pady=(10, 15), sticky="ew")
        
        search_btn = ctk.CTkButton(
            form_frame,
            text="بحث",
            command=self.load_student_for_edit,
            font=("Arial", 14),
            height=35,
            width=80
        )
        search_btn.grid(row=0, column=2, padx=15, pady=(10, 15))
        
        # حقول التعديل
        fields = [
            ("الاسم الأول", "edit_fname"),
            ("الاسم الثاني", "edit_sname"),
            ("الاسم الأخير", "edit_lname")
        ]
        
        self.edit_entries = {}
        for i, (label_text, name) in enumerate(fields, start=1):
            ctk.CTkLabel(form_frame, text=label_text + " :", font=("Arial", 14)).grid(
                row=i, column=0, padx=15, pady=15, sticky="e")
            entry = ctk.CTkEntry(
                form_frame,
                font=("Arial", 14),
                height=35
            )
            entry.grid(row=i, column=1, padx=15, pady=15, sticky="ew")
            self.edit_entries[name] = entry
        
        # قائمة التخصصات للتعديل
        ctk.CTkLabel(form_frame, text="التخصص :", font=("Arial", 14)).grid(
            row=4, column=0, padx=15, pady=15, sticky="e")
        self.edit_major_combo = ctk.CTkComboBox(
            form_frame,
            values=["الذكاء الاصطناعي", "علوم الحاسب", "نظم المعلومات", 
                "الأمن السيبراني", "علم البيانات", "تكنولوجيا المعلومات"],
            state="readonly",
            font=("Arial", 14),
            dropdown_font=("Arial", 14),
            height=35
        )
        self.edit_major_combo.grid(row=4, column=1, padx=15, pady=15, sticky="ew")
        
        # زر التعديل
        update_btn = ctk.CTkButton(
            form_frame, 
            text="تحديث البيانات", 
            command=self.update_student,
            fg_color="#0277BD",
            hover_color="#01579B",
            font=("Arial", 16, "bold"),
            height=40
        )
        update_btn.grid(row=5, column=0, columnspan=3, pady=(25, 15), sticky="ew")
        
        # جعل الحقول متساوية العرض
        form_frame.grid_columnconfigure(1, weight=1)
    
    def load_student_for_edit(self):
        """تحميل بيانات الطالب للتعديل"""
        try:
            student_id = self.edit_id_entry.get().strip()
            if not student_id:
                raise ValueError("يجب إدخال رقم الطالب")
            
            if not student_id.isdigit():
                raise ValueError("رقم الطالب يجب أن يكون رقماً")
            
            self.cursor.execute("SELECT * FROM students WHERE id=?", (student_id,))
            student = self.cursor.fetchone()
            
            if not student:
                raise ValueError("لا يوجد طالب بهذا الرقم")
            
            # تعبئة الحقول بالبيانات
            self.edit_entries["edit_fname"].delete(0, "end")
            self.edit_entries["edit_fname"].insert(0, student[1])
            
            self.edit_entries["edit_sname"].delete(0, "end")
            self.edit_entries["edit_sname"].insert(0, student[2])
            
            self.edit_entries["edit_lname"].delete(0, "end")
            self.edit_entries["edit_lname"].insert(0, student[3])
            
            self.edit_major_combo.set(student[4])
            
        except ValueError as e:
            messagebox.showerror("خطأ", str(e))
        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ أثناء تحميل البيانات: {str(e)}")
    
    def update_student(self):
        """تحديث بيانات الطالب في قاعدة البيانات"""
        try:
            student_id = self.edit_id_entry.get().strip()
            if not student_id:
                raise ValueError("يجب إدخال رقم الطالب")
            
            if not student_id.isdigit():
                raise ValueError("رقم الطالب يجب أن يكون رقماً")
            
            # جمع البيانات المعدلة
            data = {
                "first_name": self.edit_entries["edit_fname"].get().strip(),
                "second_name": self.edit_entries["edit_sname"].get().strip(),
                "last_name": self.edit_entries["edit_lname"].get().strip(),
                "major": self.edit_major_combo.get(),
                "id": student_id
            }
            
            # التحقق من البيانات
            if not all([data["first_name"], data["second_name"], data["last_name"]]):
                raise ValueError("جميع حقول الاسم مطلوبة")
                
            if data["major"] not in ["الذكاء الاصطناعي", "علوم الحاسب", "نظم المعلومات", 
                                "الأمن السيبراني", "علم البيانات", "تكنولوجيا المعلومات"]:
                raise ValueError("يجب اختيار تخصص صحيح")
            
            # تحديث البيانات
            self.cursor.execute(
                "UPDATE students SET first_name=?, second_name=?, last_name=?, major=? WHERE id=?",
                (data["first_name"], data["second_name"], data["last_name"], data["major"], data["id"])
            )
            self.conn.commit()
            
            messagebox.showinfo("نجاح", "تم تحديث بيانات الطالب بنجاح")
            
        except ValueError as e:
            messagebox.showerror("خطأ في الإدخال", str(e))
        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ أثناء التحديث: {str(e)}")
    
    def setup_delete_tab(self):
        """تبويب حذف الطالب"""
        tab = self.tabs["delete"]
        
        # إطار للحقول
        form_frame = ctk.CTkFrame(tab)
        form_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # حقل البحث
        ctk.CTkLabel(form_frame, text="رقم الطالب:", font=("Arial", 14)).grid(
            row=0, column=0, padx=15, pady=(20, 15), sticky="e")
        self.delete_id_entry = ctk.CTkEntry(
            form_frame, 
            placeholder_text="أدخل رقم الطالب",
            font=("Arial", 14),
            height=35
        )
        self.delete_id_entry.grid(row=0, column=1, padx=15, pady=(20, 15), sticky="ew")
        
        # زر البحث
        search_btn = ctk.CTkButton(
            form_frame,
            text="بحث",
            command=self.load_student_for_delete,
            font=("Arial", 14),
            height=35,
            width=80
        )
        search_btn.grid(row=0, column=2, padx=15, pady=(20, 15))
        
        # منطقة عرض البيانات
        self.delete_info_frame = ctk.CTkFrame(form_frame, fg_color="#1E1E1E")
        self.delete_info_frame.grid(row=1, column=0, columnspan=3, padx=15, pady=(0, 20), sticky="nsew")
        
        self.delete_info_label = ctk.CTkLabel(
            self.delete_info_frame, 
            text="", 
            justify="right",
            font=("Arial", 14),
            wraplength=400
        )
        self.delete_info_label.pack(padx=20, pady=20, fill="both", expand=True)
        
        # زر الحذف
        delete_btn = ctk.CTkButton(
            form_frame, 
            text="حذف الطالب", 
            command=self.delete_student,
            fg_color="#C62828",
            hover_color="#B71C1C",
            font=("Arial", 16, "bold"),
            height=40
        )
        delete_btn.grid(row=2, column=0, columnspan=3, pady=(0, 15), sticky="ew")
        
        # جعل الحقول متساوية العرض
        form_frame.grid_columnconfigure(1, weight=1)
        form_frame.grid_rowconfigure(1, weight=1)
    
    def load_student_for_delete(self):
        """تحميل بيانات الطالب للحذف"""
        try:
            student_id = self.delete_id_entry.get().strip()
            if not student_id:
                raise ValueError("يجب إدخال رقم الطالب")
            
            if not student_id.isdigit():
                raise ValueError("رقم الطالب يجب أن يكون رقماً")
            
            self.cursor.execute("SELECT * FROM students WHERE id=?", (student_id,))
            student = self.cursor.fetchone()
            
            if not student:
                raise ValueError("لا يوجد طالب بهذا الرقم")
            
            # عرض بيانات الطالب
            info_text = (
                f"الرقم: {student[0]}\n"
                f"الاسم: {student[1]} {student[2]} {student[3]}\n"
                f"التخصص: {student[4]}\n"
                f"تاريخ التسجيل: {student[5]}"
            )
            self.delete_info_label.configure(text=info_text)
            
        except ValueError as e:
            messagebox.showerror("خطأ", str(e))
            self.delete_info_label.configure(text="")
        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ أثناء تحميل البيانات: {str(e)}")
            self.delete_info_label.configure(text="")
    
    def delete_student(self):
        """حذف الطالب من قاعدة البيانات"""
        try:
            student_id = self.delete_id_entry.get().strip()
            if not student_id:
                raise ValueError("يجب إدخال رقم الطالب")
            
            if not student_id.isdigit():
                raise ValueError("رقم الطالب يجب أن يكون رقماً")
            
            # تأكيد الحذف
            confirm = messagebox.askyesno(
                "تأكيد الحذف",
                "هل أنت متأكد من حذف هذا الطالب؟ لا يمكن التراجع عن هذه العملية."
            )
            
            if confirm:
                self.cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
                self.conn.commit()
                
                messagebox.showinfo("نجاح", "تم حذف الطالب بنجاح")
                self.delete_id_entry.delete(0, "end")
                self.delete_info_label.configure(text="")
            
        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ أثناء الحذف: {str(e)}")
    
    def setup_search_tab(self):
        """تبويب البحث عن الطالب"""
        tab = self.tabs["search"]
        
        # إطار للحقول
        form_frame = ctk.CTkFrame(tab)
        form_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # خيارات البحث
        ctk.CTkLabel(form_frame, text="بحث حسب:", font=("Arial", 14)).grid(
            row=0, column=0, padx=15, pady=(10, 15), sticky="e")
        self.search_by = ctk.CTkComboBox(
            form_frame,
            values=["رقم الطالب", "الاسم", "التخصص"],
            state="readonly",
            font=("Arial", 14),
            dropdown_font=("Arial", 14),
            height=35
        )
        self.search_by.grid(row=0, column=1, padx=15, pady=(10, 15), sticky="ew")
        self.search_by.set("اختر طريقة البحث")
        
        # حقل البحث
        ctk.CTkLabel(form_frame, text="كلمة البحث:", font=("Arial", 14)).grid(
            row=1, column=0, padx=15, pady=15, sticky="e")
        self.search_entry = ctk.CTkEntry(
            form_frame, 
            placeholder_text="أدخل كلمة البحث",
            font=("Arial", 14),
            height=35
        )
        self.search_entry.grid(row=1, column=1, padx=15, pady=15, sticky="ew")
        
        # زر البحث
        search_btn = ctk.CTkButton(
            form_frame,
            text="بحث",
            command=self.search_students,
            font=("Arial", 14),
            height=35,
            width=80
        )
        search_btn.grid(row=1, column=2, padx=15, pady=15)
        
        # نتائج البحث
        self.search_results = ctk.CTkTextbox(
            form_frame,
            state="disabled",
            font=("Arial", 14),
            wrap="word"
        )
        self.search_results.grid(row=2, column=0, columnspan=3, padx=15, pady=(15, 20), sticky="nsew")
        
        # جعل منطقة النتائج قابلة للتوسع
        form_frame.grid_rowconfigure(2, weight=1)
        form_frame.grid_columnconfigure(1, weight=1)
    
    def search_students(self):
        """بحث عن الطلاب في قاعدة البيانات"""
        try:
            search_type = self.search_by.get()
            search_term = self.search_entry.get().strip()
            
            if search_type == "اختر طريقة البحث":
                raise ValueError("يجب اختيار طريقة البحث")
                
            if not search_term:
                raise ValueError("يجب إدخال كلمة البحث")
            
            # بناء استعلام البحث
            if search_type == "رقم الطالب":
                if not search_term.isdigit():
                    raise ValueError("رقم الطالب يجب أن يكون رقماً")
                self.cursor.execute("SELECT * FROM students WHERE id=?", (search_term,))
            elif search_type == "الاسم":
                self.cursor.execute("""SELECT * FROM students 
                                WHERE first_name LIKE ? OR second_name LIKE ? OR last_name LIKE ? 
                                OR first_name || ' ' || second_name || ' ' || last_name LIKE ?""", 
                                (f"%{search_term}%", f"%{search_term}%", f"%{search_term}%", f"%{search_term}%"))
            elif search_type == "التخصص":
                self.cursor.execute("SELECT * FROM students WHERE major LIKE ?", (f"%{search_term}%",))
            
            students = self.cursor.fetchall()
            
            # عرض النتائج
            self.search_results.configure(state="normal")
            self.search_results.delete("1.0", "end")
            
            if not students:
                self.search_results.insert("end", "لا توجد نتائج مطابقة للبحث")
            else:
                for student in students:
                    info = (
                        f"الرقم: {student[0]}\n"
                        f"الاسم: {student[1]} {student[2]} {student[3]}\n"
                        f"التخصص: {student[4]}\n"
                        f"تاريخ التسجيل: {student[5]}\n"
                        f"{'-'*50}\n\n"
                    )
                    self.search_results.insert("end", info)
            
            self.search_results.configure(state="disabled")
            
        except ValueError as e:
            messagebox.showerror("خطأ في الإدخال", str(e))
        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ أثناء البحث: {str(e)}")
    
    def setup_display_tab(self):
        """تبويب عرض جميع الطلاب"""
        tab = self.tabs["display"]
        
        # إطار للعناصر
        main_frame = ctk.CTkFrame(tab)
        main_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # إطار لعناوين الأعمدة
        header_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        header_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        # عناوين الأعمدة
        headers = ["الرقم", "الاسم الكامل", "التخصص", "تاريخ التسجيل"]
        widths = [80, 250, 150, 150]
        
        for col, (header, width) in enumerate(zip(headers, widths)):
            label = ctk.CTkLabel(
                header_frame, 
                text=header, 
                font=("Arial", 14, "bold"),
                width=width
            )
            label.grid(row=0, column=col, padx=5, pady=5, sticky="ew")
        
        # زر التحديث
        refresh_btn = ctk.CTkButton(
            header_frame,
            text="تحديث البيانات",
            command=self.display_students,
            font=("Arial", 12),
            width=120,
            height=30
        )
        refresh_btn.grid(row=0, column=len(headers), padx=5, pady=5, sticky="e")
        
        # منطقة عرض الطلاب
        self.students_canvas = ctk.CTkCanvas(main_frame, bg="#242424", highlightthickness=0)
        self.students_canvas.pack(side="left", fill="both", expand=True, pady=(0, 10))
        
        # شريط التمرير
        scrollbar = ctk.CTkScrollbar(main_frame, orientation="vertical", command=self.students_canvas.yview)
        scrollbar.pack(side="right", fill="y", pady=(0, 10))
        
        self.students_canvas.configure(yscrollcommand=scrollbar.set)
        self.students_canvas.bind('<Configure>', lambda e: self.students_canvas.configure(
            scrollregion=self.students_canvas.bbox("all")))
        
        # إطار داخلي للطلاب
        self.students_frame = ctk.CTkFrame(self.students_canvas, fg_color="transparent")
        self.students_canvas.create_window((0, 0), window=self.students_frame, anchor="nw")
        
        # عرض البيانات أول مرة
        self.display_students()
    
    def display_students(self):
        """عرض جميع الطلاب في قاعدة البيانات"""
        try:
            # مسح المحتوى القديم
            for widget in self.students_frame.winfo_children():
                widget.destroy()
            
            # جلب البيانات
            self.cursor.execute("SELECT * FROM students ORDER BY id")
            students = self.cursor.fetchall()
            
            if not students:
                label = ctk.CTkLabel(
                    self.students_frame, 
                    text="لا يوجد طلاب مسجلين بعد",
                    font=("Arial", 14)
                )
                label.pack(pady=50)
                return
            
            # عرض كل طالب
            for i, student in enumerate(students, start=1):
                # تناوب ألوان الصفوف
                if i % 2 == 0:
                    fg_color = "#2A2A2A"
                else:
                    fg_color = "#1E1E1E"
                
                student_frame = ctk.CTkFrame(
                    self.students_frame,
                    fg_color=fg_color
                )
                student_frame.pack(fill="x", padx=5, pady=2)
                
                # عرض بيانات الطالب
                ctk.CTkLabel(
                    student_frame, 
                    text=str(student[0]), 
                    font=("Arial", 12),
                    width=80
                ).pack(side="left", padx=5, pady=5)
                
                ctk.CTkLabel(
                    student_frame, 
                    text=f"{student[1]} {student[2]} {student[3]}", 
                    font=("Arial", 12),
                    width=250
                ).pack(side="left", padx=5, pady=5)
                
                ctk.CTkLabel(
                    student_frame, 
                    text=student[4], 
                    font=("Arial", 12),
                    width=150
                ).pack(side="left", padx=5, pady=5)
                
                ctk.CTkLabel(
                    student_frame, 
                    text=student[5], 
                    font=("Arial", 12),
                    width=150
                ).pack(side="left", padx=5, pady=5)
            
            # تحديث منطقة التمرير
            self.students_frame.update_idletasks()
            self.students_canvas.configure(scrollregion=self.students_canvas.bbox("all"))
            
        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ أثناء عرض البيانات: {str(e)}")
    
    def run(self):
        """تشغيل التطبيق"""
        self.app.mainloop()
        self.conn.close()  # إغلاق اتصال قاعدة البيانات عند الخروج

if __name__ == "__main__":
    app = StudentManagementSystem()
    app.run()