from tkinter import*
import PIL;
from PIL import Image,ImageTk 
from Customer import Customer_Win
from rooms import Roombooking
from details import DetailsRoom






class HotelManagementSystem:
    def __init__(self,root):
        self.root=root
        self.root.title("Hotel Management System")
        self.root.geometry("1550x800+0+0")
        
        #========== 1st image ===========
        img1= Image.open(r"C:\Users\diyap\Downloads\Hotel Management System\images\bg.png")
        img1=img1.resize((1550,140))
        self.photoimg1=ImageTk.PhotoImage(img1)
        
        lblimg=Label(self.root,image=self.photoimg1, bd=4,relief=RIDGE)
        lblimg.place(x=100,y=0,width=1500,height=140)
        
        #logo
        img2= Image.open(r"C:\Users\diyap\Downloads\Hotel Management System\images\BLogo.png")
        img2=img2.resize((230,140))
        self.photoimg2=ImageTk.PhotoImage(img2)
        
        lblimg2=Label(self.root,image=self.photoimg2, bd=4,relief=RIDGE)
        lblimg2.place(x=0,y=0,width=230,height=140)
        
        #title
        lbl_title = Label(self.root,text = "HOTEL MANAGEMENT SYSTEM", font=("times new roman", 40,"bold"),bg="midnight blue", fg="gold", bd=4,)
        lbl_title.place(x=0,y=140, width=1550,height=50)
        
        #main frame
        main_frame =Frame(self.root,bd=4,relief= RIDGE)
        main_frame.place(x=0,y=190,width=1550,height=620)
        
        #menu
        lbl_menu = Label(self.root,text = "Menu", font=("times new roman", 20,"bold"),bg="midnight blue", fg="gold", bd=4,relief=RIDGE)
        lbl_menu.place(x=0,y=193,width=235)
        
        #btn frame
        Button_frame =Frame(main_frame,bd=4,relief= RIDGE)
        Button_frame.place(x=0,y=35,width=224,height=230)
        
        cust_btn=Button(Button_frame,text="CUSTOMER", command=self.cust_details,width=22,font=("times new roman", 14,"bold"),bg="midnight blue", fg="gold",bd=4,cursor="hand2")
        cust_btn.grid(row=0,column=0, pady=1)# we have to provide row & cln to grid
        
        room_btn=Button(Button_frame,text="ROOM",command=self.roombooking,width=22,font=("times new roman", 14,"bold"),bg="midnight blue", fg="gold",bd=4,cursor="hand2")
        room_btn.grid(row=1,column=0,pady=1)
        
        details_btn=Button(Button_frame,text="DETAIL",command=self.detailsroom,width=22,font=("times new roman", 14,"bold"),bg="midnight blue", fg="gold",bd=4,cursor="hand2")
        details_btn.grid(row=2,column=0,pady=1)
        
        rep_btn=Button(Button_frame,text="REPORT",width=22,font=("times new roman", 14,"bold"),bg="midnight blue", fg="gold",bd=4,cursor="hand2")
        rep_btn.grid(row=3,column=0,pady=1)
        
        logout_btn=Button(Button_frame,text="LOG OUT",command=self.logout,width=22,font=("times new roman", 14,"bold"),bg="midnight blue", fg="gold",bd=4,cursor="hand2")
        logout_btn.grid(row=4,column=0,pady=1)
        
        #right side image
        
        img3= Image.open(r"C:\Users\diyap\OneDrive\Desktop\Certificates\MOOC C6\lobby.png")
        img3=img3.resize((1310,590))
        self.photoimg3=ImageTk.PhotoImage(img3)
        
        lblimg3=Label(main_frame,image=self.photoimg3, bd=4,relief=RIDGE)
        lblimg3.place(x=255,y=0,width=1310,height=590)
         
        # image 4
        img4= Image.open(r"C:\Users\diyap\Downloads\Hotel Management System\images\side1.jpg")
        img4=img4.resize((230,210))
        self.photoimg4=ImageTk.PhotoImage(img4)
        
        lblimg4=Label(main_frame,image=self.photoimg4, bd=4,relief=RIDGE)
        lblimg4.place(x=0,y=260,width=230,height=160)
        
        #image5
        img5= Image.open(r"C:\Users\diyap\Downloads\Hotel Management System\images\side2.jpg")
        img5=img5.resize((230,190))
        self.photoimg5=ImageTk.PhotoImage(img5)
        
        lblimg5=Label(main_frame,image=self.photoimg5, bd=4,relief=RIDGE)
        lblimg5.place(x=0,y=420,width=230,height=190)
        
    def cust_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Customer_Win(self.new_window)
        
    def roombooking(self):
        self.new_window=Toplevel(self.root)
        self.app=Roombooking(self.new_window)
        
    def detailsroom(self):
        self.new_window=Toplevel(self.root)
        self.app=DetailsRoom(self.new_window)
        
        
    def logout(self):
        self.root.destroy()
        
        
    
        
        
        
        
        
if __name__ == "__main__":
    root = Tk()
    obj=HotelManagementSystem(root)
    root.mainloop()
    