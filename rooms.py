from tkinter import*
import PIL;
from PIL import Image,ImageTk 
from tkinter import ttk
import random
from time import strftime
from datetime import datetime
import mysql.connector 
from tkinter import messagebox
import os
from dotenv import load_dotenv
load_dotenv()
user = os.getenv("DB_USER")
passw = os.getenv("password")


class Roombooking:
    def __init__(self,root):
        self.root=root
        self.root.title("Hotel Management System")
        self.root.geometry("1295x550+230+220")
        
        # variables
        self.var_contact=StringVar()
        self.var_checkin=StringVar()
        self.var_checkout=StringVar()
        self.var_roomtype=StringVar()
        self.var_roomavailable=StringVar()
        self.var_meal=StringVar()
        self.var_noofdays=StringVar()
        self.var_paidtax=StringVar()
        self.var_actualtotal=StringVar()
        self.var_total=StringVar()
        
        
        # title
        lbl_title = Label(self.root,text = "ROOM BOOKING DETAILS", font=("times new roman", 18,"bold"),bg="midnight blue", fg="gold", bd=4,)
        lbl_title.place(x=0,y=0, width=1295,height=50)
        
        #logo
        img2= Image.open(r"C:\Users\diyap\Downloads\Hotel Management System\images\BLogo.png")
        img2=img2.resize((90,40))
        self.photoimg2=ImageTk.PhotoImage(img2)
        
        lblimg2=Label(self.root,image=self.photoimg2, bd=1,relief=RIDGE)
        lblimg2.place(x=0,y=0,width=90,height=50)
        
        #label frame
        labelframeleftside = LabelFrame(self.root,bd=2,relief=RIDGE,text="Booking Details",font=("arial", 12,"bold"),padx=2)
        labelframeleftside.place(x=5,y=50,width=425,height=490)
        
        #labels and entries
        #customer contact
        lbl_cust_contact= Label(labelframeleftside,text="Customer Contact",font=("arial", 12,"bold"),padx=2,pady=6)
        lbl_cust_contact.grid(row=0,column=0,sticky=W)
        
        entry_contact=ttk.Entry(labelframeleftside,textvariable=self.var_contact,font=("arial", 13,"bold"),width=20)
        entry_contact.grid(row=0,column=1,sticky=W)
        
        # fetch data button 
        btnFetchData=Button(labelframeleftside,command=self.Fetch_contact,text="Fetch Data",font=("arial", 8,"bold"),bg="black",fg="gold",width=8)
        btnFetchData.place(x=343,y=4)
        
        #check in date
        check_in_date= Label(labelframeleftside,font=("arial", 12,"bold"),text="Check_in Date",padx=2,pady=6)
        check_in_date.grid(row=1,column=0,sticky=W)
        txtcname=ttk.Entry(labelframeleftside,textvariable=self.var_checkin,font=("arial", 13,"bold"),width=29)
        txtcname.grid(row=1,column=1)
        
        #Check_out Date
        check_out_date= Label(labelframeleftside,font=("arial", 12,"bold"),text="Check_out Date",padx=2,pady=6)
        check_out_date.grid(row=2,column=0,sticky=W)
        txt_Check_out=ttk.Entry(labelframeleftside,textvariable=self.var_checkout,font=("arial", 13,"bold"),width=29)
        txt_Check_out.grid(row=2,column=1)
        
        #Room Type
        label_RoomType=Label(labelframeleftside,font=("arial", 12,"bold"),text="Room Type:",padx=2,pady=6)
        label_RoomType.grid(row=3,column=0,sticky=W)
        
        conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
        my_cursor=conn.cursor()
        my_cursor.execute("select RoomType from details")
        ids=my_cursor.fetchall()
        
        combo_RoomType = ttk.Combobox(labelframeleftside,textvariable=self.var_roomtype,font=("arial", 12,"bold"),width=27,state=READABLE)
        combo_RoomType["value"]=ids
        combo_RoomType.current(0)
        combo_RoomType.grid(row=3,column=1)
        
        
        #Available room
        lblRoomAvailable=Label(labelframeleftside,font=("arial", 12,"bold"),text="Available Room:",padx=2,pady=6)
        lblRoomAvailable.grid(row=4,column=0,sticky=W)
        #txtRoomAvailable=ttk.Entry(labelframeleftside,textvariable=self.var_roomavailable,font=("arial", 13,"bold"),width=29)
        #txtRoomAvailable.grid(row=4,column=1)
        
        conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
        my_cursor=conn.cursor()
        my_cursor.execute("select RoomNo from details")
        rows=my_cursor.fetchall()
        
        combo_RoomAvailable = ttk.Combobox(labelframeleftside,textvariable=self.var_roomavailable,font=("arial", 12,"bold"),width=27,state=READABLE)
        combo_RoomAvailable["value"]=rows
        combo_RoomAvailable.current(0)
        combo_RoomAvailable.grid(row=4,column=1)
        
        
        #Meal
        lblmeal= Label(labelframeleftside,font=("arial", 12,"bold"),text="Meal:",padx=2,pady=6)
        lblmeal.grid(row=5,column=0,sticky=W)
        txtmeal=ttk.Entry(labelframeleftside,textvariable=self.var_meal,font=("arial", 13,"bold"),width=29)
        txtmeal.grid(row=5,column=1)
        
        
        #No of days
        lblNoOfDays= Label(labelframeleftside,font=("arial", 12,"bold"),text="No of Days:",padx=2,pady=6)
        lblNoOfDays.grid(row=6,column=0,sticky=W)
        txtNoOfDays=ttk.Entry(labelframeleftside,textvariable=self.var_noofdays,font=("arial", 13,"bold"),width=29)
        txtNoOfDays.grid(row=6,column=1)
        
        
        #Paid Tax
        lblPaidtax= Label(labelframeleftside,font=("arial", 12,"bold"),text="Paid Tax:",padx=2,pady=6)
        lblPaidtax.grid(row=7,column=0,sticky=W)
        txtpaidtax=ttk.Entry(labelframeleftside,textvariable=self.var_paidtax,font=("arial", 13,"bold"),width=29)
        txtpaidtax.grid(row=7,column=1)
        
        
        #Sub Total
        lblSubTotal= Label(labelframeleftside,font=("arial", 12,"bold"),text="Sub Total:",padx=2,pady=6)
        lblSubTotal.grid(row=8,column=0,sticky=W)
        txtSubTotal=ttk.Entry(labelframeleftside,textvariable=self.var_actualtotal,font=("arial", 13,"bold"),width=29)
        txtSubTotal.grid(row=8,column=1)
        
        #Total Cost
        lblTotal_Cost= Label(labelframeleftside,font=("arial", 12,"bold"),text="Total Cost:",padx=2,pady=6)
        lblTotal_Cost.grid(row=9,column=0,sticky=W)
        txtTotal_Cost=ttk.Entry(labelframeleftside,textvariable=self.var_total,font=("arial", 13,"bold"),width=29)
        txtTotal_Cost.grid(row=9,column=1)
        
        # bill butoon
        btnBill=Button(labelframeleftside,text="Bill",command=self.total,font=("arial", 12,"bold"),bg="black",fg="gold",width=9)
        btnBill.grid(row=10,column=0,padx=1,sticky=W)
        
        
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
        
        # right side image
        img3= Image.open(r"C:\Users\diyap\Downloads\Hotel Management System\images\room.jpg")
        img3=img3.resize((500,300))
        self.photoimg3=ImageTk.PhotoImage(img3)
        
        lblimg3=Label(self.root,image=self.photoimg3, bd=1,relief=RIDGE)
        lblimg3.place(x=790,y=55,width=500,height=300)
        
        
        # table frame search system
        Table_Frame = LabelFrame(self.root,bd=2,relief=RIDGE,text="Records",font=("arial", 12,"bold"),padx=2)
        Table_Frame.place(x=435,y=280,width=860,height=260)
        
        lblSearchBy= Label(Table_Frame,font=("arial", 12,"bold"),text="Search:", bg="red",fg="white")
        lblSearchBy.grid(row=0,column=0,sticky=W,padx=2)
        
        self.search_var= StringVar()
        combo_search = ttk.Combobox(Table_Frame,textvariable=self.search_var ,font=("arial", 12,"bold"),width=24,state=READABLE)
        combo_search["value"]=("Contact","Room")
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
        detail_table.place(x=0,y=50,width=860,height=180)
        
        scroll_x= ttk.Scrollbar(detail_table,orient=HORIZONTAL)
        scroll_y= ttk.Scrollbar(detail_table,orient=VERTICAL)
        
        self.room_table= ttk.Treeview(detail_table,column=("Contact","CheckinDate","CheckoutDate","RoomType","RoomAvailable","Meal","NoofDays"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        
        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)
        
        
        self.room_table.heading("Contact",text="Contact")
        self.room_table.heading("CheckinDate",text="Check_in")
        self.room_table.heading("CheckoutDate",text="Check_out")
        self.room_table.heading("RoomType",text="Room Type")
        self.room_table.heading("RoomAvailable",text="Room No")
        self.room_table.heading("Meal",text="Meal")
        self.room_table.heading("NoofDays",text="NoOfDays")
        
        self.room_table["show"]="headings"
        
        self.room_table.column("Contact",width=100)
        self.room_table.column("CheckinDate",width=100)
        self.room_table.column("CheckoutDate",width=100)
        self.room_table.column("RoomType",width=100)
        self.room_table.column("RoomAvailable",width=100)
        self.room_table.column("Meal",width=100)
        self.room_table.column("NoofDays",width=100)

        self.room_table.pack(fill=BOTH,expand=1)
        
        
        self.room_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()
        
        
        
    #==================== add data======================    
    def add_data(self):
        if self.var_contact.get()=="" or self.var_checkin.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into room values(%s,%s,%s,%s,%s,%s,%s)",(
                                    self.var_contact.get(),
                                    self.var_checkin.get(),
                                    self.var_checkout.get(),
                                    self.var_roomtype.get(),
                                    self.var_roomavailable.get(),
                                    self.var_meal.get(),
                                    self.var_noofdays.get()
                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Room Booked",parent=self.root)
            except Exception as es:
                messagebox.showwarning("Warning",f"Something went wrong:{str(es)}",parent=self.root)
    
    

    #===================== fetch data from db================================

    def fetch_data(self):
        
        conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from room")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.room_table.delete(*self.room_table.get_children())
            for i in rows:
                self.room_table.insert("",END,values=i)
            conn.commit()
        conn.close()
        
        
    #======================================== getcursor====================    
    def get_cursor(self,event=""):
        cursor_row=self.room_table.focus()
        content=self.room_table.item(cursor_row)
        row=content["values"]
        
        self.var_contact.set(row[0]),
        self.var_checkin.set(row[1]),
        self.var_checkout.set(row[2]),
        self.var_roomtype.set(row[3]),
        self.var_roomavailable.set(row[4]),
        self.var_meal.set(row[5]),
        self.var_noofdays.set(row[6]) 
        
    #======================Update button========================
    
    def update(self):
        if self.var_contact.get()=="":
            messagebox.showerror("Error","Please enter contact number",parent=self.root)
        else:
            conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
            my_cursor=conn.cursor()
            
            my_cursor.execute("update room set check_in=%s,check_out=%s,roomtype=%s,roomavailable=%s,meal=%s,noOfdays=%s where Contact=%s",(
                self.var_checkin.get(),
                self.var_checkout.get(),
                self.var_roomtype.get(),
                self.var_roomavailable.get(),
                self.var_meal.get(),
                self.var_noofdays.get(),
                self.var_contact.get()
               
            ))
            
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Update","Room details has beed updated",parent=self.root)
            
            
    #========================= delete button=======================        
    def mDelete(self):
        mDelete=messagebox.askyesno("Hotel Management System", "Do you want to delete this customer",parent=self.root)
        if mDelete>0:
            conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
            my_cursor=conn.cursor()
            query="delete from room where Contact=%s"
            value=(self.var_contact.get(),)
            my_cursor.execute(query,value)  
        else:
            if not mDelete:
                return
        conn.commit()
        self.fetch_data()
        conn.close()
        
    #==================================reset===========================
    
    def reset(self):
        self.var_contact.set(""),
        self.var_checkin.set(""),
        self.var_checkout.set(""),
        self.var_roomtype.set(""),
        self.var_roomavailable.set(""),
        self.var_meal.set(""),
        self.var_noofdays.set(""),
        self.var_paidtax.set(""),
        self.var_actualtotal.set(""),
        self.var_total.set("")
        
    
        
    
        

    
    #=========================== All data fetch===========================
    def Fetch_contact(self):
        if self.var_contact.get()=="":
            messagebox.showerror("Error","Please enter contact number")
        else:
            conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
            my_cursor=conn.cursor()
            query=("select Name from customer where Mobile=%s")
            value=(self.var_contact.get(),)
            my_cursor.execute(query,value)
            row=my_cursor.fetchone()
            
            if row==None:
                messagebox.showerror("Error","Not found",parent=self.root)
            else:
                conn.commit()
                conn.close()
                
                showDataFrame=Frame(self.root,bd=4,relief=RIDGE,padx=2)
                showDataFrame.place(x=450,y=55,width=300,height=180)
                
                
                lblName=Label(showDataFrame,text="Name:",font=("arial",12,"bold"))
                lblName.place(x=0,y=0)
                
                lbl=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=0)
                
                
            #=============== gender===============
                conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
                my_cursor=conn.cursor()
                query=("select Gender from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                
                lblGender=Label(showDataFrame,text="Gender:",font=("arial",12,"bold"))
                lblGender.place(x=0,y=30)
                
                lbl2=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl2.place(x=90,y=30)
                
             #=============== email ===============
                conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
                my_cursor=conn.cursor()
                query=("select Email from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                
                lblGender=Label(showDataFrame,text="Email ID:",font=("arial",12,"bold"))
                lblGender.place(x=0,y=60)
                
                lbl3=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl3.place(x=90,y=60)
            
            #=============== Nationality ===============
                conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
                my_cursor=conn.cursor()
                query=("select Nationality from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                
                lblGender=Label(showDataFrame,text="Nationality:",font=("arial",12,"bold"))
                lblGender.place(x=0,y=90)
                
                lbl4=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl4.place(x=90,y=90)
                
            #=============== Address ===============
                conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
                my_cursor=conn.cursor()
                query=("select Address from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                
                lblGender=Label(showDataFrame,text="Address:",font=("arial",12,"bold"))
                lblGender.place(x=0,y=120)
                
                lbl3=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl3.place(x=90,y=120)
                
                
    #====================search system============================            
    def search(self):
        
    
        # conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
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
                query = f"SELECT * FROM room WHERE {column} LIKE %s"
                value = ("%" + search_input + "%",)
                my_cursor.execute(query, value)

                rows = my_cursor.fetchall()
                if rows:
                    self.room_table.delete(*self.room_table.get_children())
                    for row in rows:
                        self.room_table.insert("", END, values=row)
                        conn.commit()
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred:\n{str(e)}")
        finally:
            conn.close() 
        
    
    
    #=========================total===================            
    def total(self):
        inDate= self.var_checkin.get()
        outDate= self.var_checkout.get()
        inDate=datetime.strptime(inDate,"%d/%m/%Y")
        outDate=datetime.strptime(outDate,"%d/%m/%Y")
        
        self.var_noofdays.set(abs(outDate-inDate).days)
        
        if (self.var_meal.get()=="Breakfast" and self.var_roomtype.get()=="Double"):
            q1=float(300)
            q2=float(800)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3+q4)
            Tax="Rs."+str("%.2f"%((q5)*0.1))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.1)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
            
        elif (self.var_meal.get()=="Lunch" and self.var_roomtype.get()=="Single"):
            q1=float(300)
            q2=float(800)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3+q4)
            Tax="Rs."+str("%.2f"%((q5)*0.1))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.1)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
            
        elif (self.var_meal.get()=="Dinner" and self.var_roomtype.get()=="Luxury"):
            
            q1=float(300)
            q2=float(800)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3+q4)
            Tax="Rs."+str("%.2f"%((q5)*0.1))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.1)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
            
        elif (self.var_meal.get()=="Lunch" and self.var_roomtype.get()=="Duplex"):
            
            q1=float(500)
            q2=float(1000)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3+q4)
            Tax="Rs."+str("%.2f"%((q5)*0.1))
            ST="Rs."+str("%.2f"%((q5)))
            TT="Rs."+str("%.2f"%(q5+((q5)*0.1)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
                     
                
            
            
        
        
        
        
        
        









if __name__ == "__main__":
    root=Tk()
    obj=Roombooking(root)
    root.mainloop()
    