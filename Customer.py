from tkinter import*
import PIL;
from PIL import Image,ImageTk 
from tkinter import ttk
import random
import mysql.connector 
from tkinter import messagebox
import os
from dotenv import load_dotenv
load_dotenv()
user = os.getenv("DB_USER")
passw = os.getenv("password")

class Customer_Win:
    def __init__(self,root):
        self.root=root
        self.root.title("Hotel Management System")
        self.root.geometry("1295x550+230+220")
        
        # variables
        self.var_ref=StringVar()
        x=random.randint(1000,9999)
        self.var_ref.set(str(x))
        
        self.var_cust_name =  StringVar()
        self.var_mother=StringVar()
        self.var_gender=StringVar()
        self.var_post=StringVar()
        self.var_mobile=StringVar()
        self.var_email=StringVar()
        self.var_nationality=StringVar()
        self.var_address=StringVar()
        self.var_id_proof=StringVar()
        self.var_id_number=StringVar()
        
        
        
        
        # title
        lbl_title = Label(self.root,text = "ADD CUSTOMER DETAILS", font=("times new roman", 18,"bold"),bg="midnight blue", fg="gold", bd=4,)
        lbl_title.place(x=0,y=0, width=1295,height=50)
        
         #logo
        img2= Image.open(r"C:\Users\diyap\Downloads\Hotel Management System\images\BLogo.png")
        img2=img2.resize((90,40))
        self.photoimg2=ImageTk.PhotoImage(img2)
        
        lblimg2=Label(self.root,image=self.photoimg2, bd=1,relief=RIDGE)
        lblimg2.place(x=0,y=0,width=90,height=50)
        
        #label frame
        labelframeleftside = LabelFrame(self.root,bd=2,relief=RIDGE,text="Customer Details",font=("arial", 12,"bold"),padx=2)
        labelframeleftside.place(x=5,y=50,width=425,height=490)
        
        #labels and entries
        #customer reference
        lbl_cust_ref= Label(labelframeleftside,text="Customer Ref",font=("arial", 12,"bold"),padx=2,pady=6)
        lbl_cust_ref.grid(row=0,column=0,sticky=W)
        
        entry_ref=ttk.Entry(labelframeleftside,textvariable=self.var_ref,font=("arial", 13,"bold"),width=29,state="readonly")
        entry_ref.grid(row=0,column=1)
        
        #customer name
        cname= Label(labelframeleftside,font=("arial", 12,"bold"),text="Customer Name",padx=2,pady=6)
        cname.grid(row=1,column=0,sticky=W)
        txtcname=ttk.Entry(labelframeleftside,textvariable=self.var_cust_name,font=("arial", 13,"bold"),width=29)
        txtcname.grid(row=1,column=1)
        
        #mother name
        lblmname= Label(labelframeleftside,font=("arial", 12,"bold"),text="Mother Name",padx=2,pady=6)
        lblmname.grid(row=2,column=0,sticky=W)
        txtmname=ttk.Entry(labelframeleftside,textvariable=self.var_mother,font=("arial", 13,"bold"),width=29)
        txtmname.grid(row=2,column=1)
        
        # gender combobox
        label_gender=Label(labelframeleftside,font=("arial", 12,"bold"),text="Gender",padx=2,pady=6)
        label_gender.grid(row=3,column=0,sticky=W)
        combo_gen = ttk.Combobox(labelframeleftside,textvariable=self.var_gender,font=("arial", 12,"bold"),width=27,state=READABLE)
        combo_gen["value"]=("Male","Female","Other")
        combo_gen.current(0)
        combo_gen.grid(row=3,column=1)
        
        
        #postcode
        lblPostCode= Label(labelframeleftside,font=("arial", 12,"bold"),text="PostCode",padx=2,pady=6)
        lblPostCode.grid(row=4,column=0,sticky=W)
        txtmname=ttk.Entry(labelframeleftside,textvariable=self.var_post,font=("arial", 13,"bold"),width=29)
        txtmname.grid(row=4,column=1)
        
        #mobilenumber
        lblMobile= Label(labelframeleftside,font=("arial", 12,"bold"),text="Mobile:",padx=2,pady=6)
        lblMobile.grid(row=5,column=0,sticky=W)
        txtmname=ttk.Entry(labelframeleftside,textvariable=self.var_mobile,font=("arial", 13,"bold"),width=29)
        txtmname.grid(row=5  ,column=1)
        
        #email
        lblEmail= Label(labelframeleftside,font=("arial", 12,"bold"),text="Email:",padx=2,pady=6)
        lblEmail.grid(row=6,column=0,sticky=W)
        txtmname=ttk.Entry(labelframeleftside,textvariable=self.var_email,font=("arial", 13,"bold"),width=29)
        txtmname.grid(row=6,column=1)
        
        #nationality
        lblNationality= Label(labelframeleftside,font=("arial", 12,"bold"),text="Nationality:",padx=2,pady=6)
        lblNationality.grid(row=7,column=0,sticky=W)
        combo_id = ttk.Combobox(labelframeleftside,textvariable=self.var_nationality,font=("arial", 12,"bold"),width=27,state=READABLE)
        combo_id["value"]=("Indian","USA","UAE", "Australian")
        combo_id.current(0)
        combo_id.grid(row=7,column=1)
        
        
        # idproof type combobox
        lblIdProof= Label(labelframeleftside,font=("arial", 12,"bold"),text="ID Proof Type:",padx=2,pady=6)
        lblIdProof.grid(row=8,column=0,sticky=W)
        combo_id = ttk.Combobox(labelframeleftside,textvariable=self.var_id_proof,font=("arial", 12,"bold"),width=27,state=READABLE)
        combo_id["value"]=("Aadhar Card","Pan Card","Voter ID", "Other")
        combo_id.current(0)
        combo_id.grid(row=8,column=1)
        
 
        # id number
        lblIdNumber= Label(labelframeleftside,font=("arial", 12,"bold"),text="Id Number:",padx=2,pady=6)
        lblIdNumber.grid(row=9,column=0,sticky=W)
        txtmname=ttk.Entry(labelframeleftside,textvariable=self.var_id_number,font=("arial", 13,"bold"),width=29)
        txtmname.grid(row=9,column=1)
        
        # address
        lblAddress= Label(labelframeleftside,font=("arial", 12,"bold"),text="Address",padx=2,pady=6)
        lblAddress.grid(row=10,column=0,sticky=W)
        txtmname=ttk.Entry(labelframeleftside,textvariable=self.var_address,font=("arial", 13,"bold"),width=29)
        txtmname.grid(row=10,column=1)
        
        
        # buttons
        
        btn_frame = Frame(labelframeleftside,bd=2,relief=RIDGE)
        btn_frame.place(x=0,y=400,width=412,height=40)
        
        # 1st button
        btnAdd=Button(btn_frame,text="Add",command=self.add_data,font=("arial", 12,"bold"),bg="black",fg="gold",width=9)
        btnAdd.grid(row=0,column=0,padx=1)
        
        #2 btn
        btnUpdate=Button(btn_frame,text="Update",command=self.update,font=("arial", 12,"bold"),bg="black",fg="gold",width=9)
        btnUpdate.grid(row=0,column=1,padx=1)
        
        # 3btn
        btnDelete=Button(btn_frame,text="Delete",command=self.mDelete,font=("arial", 12,"bold"),bg="black",fg="gold",width=9)
        btnDelete.grid(row=0,column=2,padx=1)
        
        # 4th btn
        btnReset=Button(btn_frame,text="Reset",command=self.reset,font=("arial", 12,"bold"),bg="black",fg="gold",width=9)
        btnReset.grid(row=0,column=3,padx=1)
        
        # table frame search system
        Table_Frame = LabelFrame(self.root,bd=2,relief=RIDGE,text="Records",font=("arial", 12,"bold"),padx=2)
        Table_Frame.place(x=435,y=50,width=860,height=490)
        
        lblSearchBy= Label(Table_Frame,font=("arial", 12,"bold"),text="Search:", bg="red",fg="white")
        lblSearchBy.grid(row=0,column=0,sticky=W,padx=2)
        
        self.search_var= StringVar()
        combo_search = ttk.Combobox(Table_Frame,textvariable=self.search_var ,font=("arial", 12,"bold"),width=24,state=READABLE)
        combo_search["value"]=("Ref","Mobile")
        combo_search.current(0)
        combo_search.grid(row=0,column=1,padx=2)
        
        
        self.txt_search=StringVar()
        txtSearch=ttk.Entry(Table_Frame,textvariable=self.txt_search,font=("arial", 13,"bold"),width=24)
        txtSearch.grid(row=0,column=2,padx=2)
        
        btnSearch=Button(Table_Frame,text="Search",command=self.search,font=("arial", 12,"bold"),bg="black",fg="gold",width=9)
        btnSearch.grid(row=0,column=3,padx=1)
    
        btnShowAll=Button(Table_Frame,text="Show All",command=self.fetch_data,font=("arial", 12,"bold"),bg="black",fg="gold",width=9)
        btnShowAll.grid(row=0,column=4,padx=1)
        
        
        
        # show data table
        detail_table = Frame(Table_Frame,bd=2,relief=RIDGE)
        detail_table.place(x=0,y=50,width=860,height=350)
        
        scroll_x= ttk.Scrollbar(detail_table,orient=HORIZONTAL)
        scroll_y= ttk.Scrollbar(detail_table,orient=VERTICAL)
        
        self.Cust_deails_table= ttk.Treeview(detail_table,column=("Ref","Name","Mother's Name","Gender","Post","mobile","email","nationality","Idproof","idnumber","address"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        
        scroll_x.config(command=self.Cust_deails_table.xview)
        scroll_y.config(command=self.Cust_deails_table.yview)
        
        
        self.Cust_deails_table.heading("Ref",text="Refer No")
        self.Cust_deails_table.heading("Name",text="Name")
        self.Cust_deails_table.heading("Mother's Name",text=" Mother's Name")
        self.Cust_deails_table.heading("Gender",text="Gender")
        self.Cust_deails_table.heading("Post",text="PostCode")
        self.Cust_deails_table.heading("mobile",text="Mobile No")
        self.Cust_deails_table.heading("email",text="Email")
        self.Cust_deails_table.heading("nationality",text="Nationality")
        self.Cust_deails_table.heading("Idproof",text="Idproof")
        self.Cust_deails_table.heading("idnumber",text="Id Number")
        self.Cust_deails_table.heading("address",text="Address")
        
        self.Cust_deails_table["show"]="headings"
        
        self.Cust_deails_table.column("Ref",width=100)
        self.Cust_deails_table.column("Name",width=100)
        self.Cust_deails_table.column("Mother's Name",width=100)
        self.Cust_deails_table.column("Gender",width=100)
        self.Cust_deails_table.column("Post",width=100)
        self.Cust_deails_table.column("mobile",width=100)
        self.Cust_deails_table.column("email",width=100)
        self.Cust_deails_table.column("nationality",width=100)
        self.Cust_deails_table.column("Idproof",width=100)
        self.Cust_deails_table.column("idnumber",width=100)
        self.Cust_deails_table.column("address",width=100)


        
        self.Cust_deails_table.pack(fill=BOTH,expand=1)
        self.Cust_deails_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()
        
        
    def add_data(self):
        if self.var_mobile.get()=="" or self.var_mother.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into customer values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", (
                    self.var_ref.get(),
                    self.var_cust_name.get(),
                    self.var_mother.get(),
                    self.var_gender.get(),
                    self.var_post.get(),
                    self.var_mobile.get(),
                    self.var_email.get(),
                    self.var_nationality.get(),
                    self.var_id_proof.get(),
                    self.var_id_number.get(),
                    self.var_address.get(),
                    
                    ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","customer has beed added",parent=self.root)
            except Exception as es:
                messagebox.showwarning("Warning",f"Something went wrong:{str(es)}",parent=self.root)
            
    def fetch_data(self):
        
        conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from customer")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.Cust_deails_table.delete(*self.Cust_deails_table.get_children())
            for i in rows:
                self.Cust_deails_table.insert("",END,values=i)
            conn.commit()
        conn.close()
    
    def get_cursor(self,event=""):
        cursor_row=self.Cust_deails_table.focus()
        content=self.Cust_deails_table.item(cursor_row)
        row=content["values"]
        
        self.var_ref.set(row[0]),
        self.var_cust_name.set(row[1]),
        self.var_mother.set(row[2]),
        self.var_gender.set(row[3]),
        self.var_post.set(row[4]),
        self.var_mobile.set(row[5]),
        self.var_email.set(row[6]),
        self.var_nationality.set(row[7]),
        self.var_id_proof.set(row[8]),
        self.var_id_number.set(row[9]),
        self.var_address.set(row[10])    
        
    def update(self):
        if self.var_mobile.get()=="":
            messagebox.showerror("Error","Please enter mobile number",parent=self.root)
        else:
            conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
            my_cursor=conn.cursor()
            my_cursor.execute("update customer set Name=%s,Gender=%s,Post=%s,Mobile=%s,Email=%s,Nationality=%s,Idproof=%s,Idnumber=%s,Address=%s where Ref=%s",(
                self.var_cust_name.get(),
                self.var_gender.get(),
                self.var_post.get(),
                self.var_mobile.get(),
                self.var_email.get(),
                self.var_nationality.get(),
                self.var_id_proof.get(),
                self.var_id_number.get(),
                self.var_address.get(),                 
                self.var_ref.get()
            ))
            
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Update","Customer details has beed updated",parent=self.root)
    
    
    def mDelete(self):
        mDelete=messagebox.askyesno("Hotel Management System", "Do you want to delete this customer",parent=self.root)
        if mDelete>0:
            conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
            my_cursor=conn.cursor()
            query="delete from customer where Ref=%s"
            value=(self.var_ref.get(),)
            my_cursor.execute(query,value)  
        else:
            if not mDelete:
                return
        conn.commit()
        self.fetch_data()
        conn.close()     
    
    def reset(self):
        #self.var_ref.set(""),
        self.var_cust_name.set("")
        self.var_mother.set(""),
        #self.var_gender.set(""),
        self.var_post.set(""),
        self.var_mobile.set(""),
        self.var_email.set(""),
        #self.var_nationality.set(""),
        #self.var_id_proof.set(""),
        self.var_id_number.set(""),
        self.var_address.set("")
        
        x=random.randint(1000,9999)
        self.var_ref.set(str(x))
    
         
    def search(self):
        
    
        # conn= mysql.connector.connect(host="127.0.0.1",username="root",password=passw,database="management")
        # my_cursor=conn.cursor()
        # my_cursor.execute("select * from customer where"+str(self.search_var.get())+"'%"+str(self.txt_search.get())+"%'")
       
        # rows=my_cursor.fetchall()
        # if len (rows)!=0:
            
        #     self.Cust_deails_table.delete(*self.Cust_deails_table.get_children())
        #     for i in rows:
        #         self.Cust_deails_table.insert("",END,values=i)
        #     conn.commit
        # conn.close()  
        try:
            conn = mysql.connector.connect(
                host="127.0.0.1",
                username=user,
                password=passw,
                database="management"
            )
            my_cursor = conn.cursor()

            # Get the column to search (e.g., 'id', 'name', etc.)
            column = self.search_var.get()
            search_input = self.txt_search.get()

            if column and search_input:
                query = f"SELECT * FROM customer WHERE {column} LIKE %s"
                value = ("%" + search_input + "%",)
                my_cursor.execute(query, value)

                rows = my_cursor.fetchall()
                if rows:
                    self.Cust_deails_table.delete(*self.Cust_deails_table.get_children())
                    for row in rows:
                        self.Cust_deails_table.insert("", END, values=row)
                        conn.commit()
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred:\n{str(e)}")
        finally:
            conn.close()             
        
                  
        
        
        
        
        

if __name__ == "__main__":
    root=Tk()
    obj=Customer_Win(root)
    root.mainloop()
    