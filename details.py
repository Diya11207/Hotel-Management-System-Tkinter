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


class DetailsRoom:
    def __init__(self,root):
        self.root=root
        self.root.title("Hotel Management System")
        self.root.geometry("1295x550+230+220")
        
        
        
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
        labelframeleftside = LabelFrame(self.root,bd=2,relief=RIDGE,text="New Room Add",font=("arial", 12,"bold"),padx=2)
        labelframeleftside.place(x=5,y=50,width=540,height=350)
        
        #labels and entries
        #floor 
        lbl_floor= Label(labelframeleftside,text="floor:",font=("arial", 12,"bold"),padx=2,pady=6)
        lbl_floor.grid(row=0,column=0,sticky=W)
        
        self.var_floor=StringVar()
        entry_floor=ttk.Entry(labelframeleftside,textvariable=self.var_floor,font=("arial", 13,"bold"),width=20)
        entry_floor.grid(row=0,column=1,sticky=W)
        
        #Room no
        lbl_RoomNo= Label(labelframeleftside,text="Room No:",font=("arial", 12,"bold"),padx=2,pady=6)
        lbl_RoomNo.grid(row=1,column=0,sticky=W)
        
        self.var_RoomNo=StringVar()
        entry_RRoomType=ttk.Entry(labelframeleftside,textvariable=self.var_RoomNo,font=("arial", 13,"bold"),width=20)
        entry_RRoomType.grid(row=1,column=1,sticky=W)
        
        #RoomType 
        lbl_RoomType= Label(labelframeleftside,text="Room Type:",font=("arial", 12,"bold"),padx=2,pady=6)
        lbl_RoomType.grid(row=2,column=0,sticky=W)
        
        self.var_RoomType=StringVar()        
        entry_RoomType=ttk.Entry(labelframeleftside,textvariable=self.var_RoomType,font=("arial", 13,"bold"),width=20)
        entry_RoomType.grid(row=2,column=1,sticky=W)
        
        
        # buttons
        btn_frame = Frame(labelframeleftside,bd=2,relief=RIDGE)
        btn_frame.place(x=50,y=200,width=412,height=40)
        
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
        Table_Frame = LabelFrame(self.root,bd=2,relief=RIDGE,text=" Show Room Details",font=("arial", 12,"bold"),padx=2)
        Table_Frame.place(x=600,y=50,width=600,height=350)
        
        
        scroll_x= ttk.Scrollbar(Table_Frame,orient=HORIZONTAL)
        scroll_y= ttk.Scrollbar(Table_Frame,orient=VERTICAL)
        self.room_table= ttk.Treeview(Table_Frame,column=("floor","RoomNo","RoomType"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        
        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)
        
        
        self.room_table.heading("floor",text="Floor")
        self.room_table.heading("RoomNo",text="Room No")
        self.room_table.heading("RoomType",text="Room Type")
        
        self.room_table["show"]="headings"
        
        self.room_table.column("floor",width=100)
        self.room_table.column("RoomNo",width=100)
        self.room_table.column("RoomType",width=100)
        
        self.room_table.pack(fill=BOTH,expand=1)
        self.room_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()
        
    def add_data(self):
        if self.var_floor.get()=="" or self.var_RoomType.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into details values(%s,%s,%s)",(
                                    self.var_floor.get(),
                                    self.var_RoomNo.get(),
                                    self.var_RoomType.get()
                                    
                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","New Room Added Successfully",parent=self.root)
            except Exception as es:
                messagebox.showwarning("Warning",f"Something went wrong:{str(es)}",parent=self.root)
    
    
    #=====================fetch data===========================
    def fetch_data(self):
        
        conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from details")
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
        
        self.var_floor.set(row[0]),
        self.var_RoomNo.set(row[1]),
        self.var_RoomType.set(row[2])   
        
    def update(self):
        if self.var_floor.get()=="":
            messagebox.showerror("Error","Please enter Room No",parent=self.root)
        else:
            conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
            my_cursor=conn.cursor()
            my_cursor.execute("update details set floor=%s,RoomType=%s where RoomNo=%s",(
                self.var_floor.get(),
                self.var_RoomType.get(),
                self.var_RoomNo.get()
               
               
            ))
            
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Update","Room details has beed updated",parent=self.root)
              
    #========================= delete button=======================        
    def mDelete(self):
        mDelete=messagebox.askyesno("Hotel Management System", "Do you want to delete this Room",parent=self.root)
        if mDelete>0:
            conn= mysql.connector.connect(host="127.0.0.1",username=user,password=passw,database="management")
            my_cursor=conn.cursor()
            query="delete from details where RoomNo=%s"
            value=(self.var_RoomNo.get(),)
            my_cursor.execute(query,value)  
        else:
            if not mDelete:
                return
        conn.commit()
        self.fetch_data()
        conn.close()
        
    #==================================reset===========================
    
    def reset(self):
        self.var_floor.set(""),
        self.var_RoomNo.set(""),
        self.var_RoomType.set("")
        
        
        
        
        
if __name__ == "__main__":
    root=Tk()
    obj=DetailsRoom(root)
    root.mainloop()
    