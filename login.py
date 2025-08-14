from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk  
from tkinter import messagebox
from hotel import HotelManagementSystem


class login_window:
    def __init__(self,root):
        self.root=root
        self.root.title("Login")
        self.root.geometry("1550x880+0+0")
        
        
        self.bg=ImageTk.PhotoImage(file=r"C:\Users\diyap\Downloads\Hotel Management System\images\lobby.jpg")
        
        lbl_bg = Label(self.root,image=self.bg)
        lbl_bg.place(x=0,y=0,relwidth=1,relheight=1)
        
        frame=Frame(self.root,bg="Black")
        frame.place(x=610,y=170,width=340,height=450)
        
        img1=Image.open(r"C:\Users\diyap\Downloads\Hotel Management System\images\login_user_icon-removebg-preview.png")
        img1=img1.resize((100,100))    
        self.photoimage1=ImageTk.PhotoImage(img1)
        lblimg1=Label(image=self.photoimage1,bg="black",borderwidth=0)
        lblimg1.place(x=730,y=175,width=100,height=100)
        
        get_str=Label(frame,text="Get Started", font=("times new roman",20,"bold"),fg="white",bg="black")
        get_str.place(x=95,y=100)
        
        
        # labels
        username=lbl=Label(frame,text="Username", font=("times new roman",15,"bold"),fg="white",bg="black")
        username.place(x=70,y=155)
        
        self.textuser=ttk.Entry(frame,font=("times new roman",15,"bold"))
        self.textuser.place(x=40,y=180,width=270) 
        
        img2=Image.open(r"C:\Users\diyap\Downloads\Hotel Management System\images\login_user_icon-removebg-preview.png")
        img2=img2.resize((25,25))    
        self.photoimage2=ImageTk.PhotoImage(img2)
        lblimg2=Label(image=self.photoimage2,bg="black",borderwidth=0)
        lblimg2.place(x=650,y=323,width=25,height=25)
        
        password=lbl=Label(frame,text="Password", font=("times new roman",15,"bold"),fg="white",bg="black")
        password.place(x=70,y=225)
        
        self.textpass=ttk.Entry(frame,font=("times new roman",15,"bold"))
        self.textpass.place(x=40,y=250,width=270) 
        
        img3=Image.open(r"C:\Users\diyap\Downloads\Hotel Management System\images\password_icon-removebg-preview (1).png")
        img3=img3.resize((25,25))    
        self.photoimage3=ImageTk.PhotoImage(img3)
        lblimg3=Label(image=self.photoimage3,bg="black",borderwidth=0)
        lblimg3.place(x=650,y=395,width=25,height=25)
        
        
        
        #====================login button======================
        loginbtn=Button(frame,text="Login",command=self.login,font=("times new roman",15,"bold"),bd=3,relief=RIDGE,fg="white",bg="#6C88C4",activeforeground="white",activebackground="#6C88C4")
        loginbtn.place(x=110,y=300,width=120,height=35)
        
        
        #====================register button======================
        registerbtn=Button(frame,text="New User?",font=("times new roman",10,"bold"),bd=3,borderwidth=0,fg="white",bg="black",activeforeground="white",activebackground="black")
        registerbtn.place(x=0,y=350,width=160)
        
        #===============forgot password==============
        loginbtn=Button(frame,text="Forget Password",font=("times new roman",10,"bold"),bd=3,borderwidth=0,fg="white",bg="black",activeforeground="white",activebackground="black")
        loginbtn.place(x=10,y=370,width=160)
        
        
    def login(self):
        if self.textuser.get()=="" or self.textpass.get()=="":
            messagebox.showerror("Error","All fields required")
        elif self.textuser.get()=="Diya" and self.textpass.get()=="pathak":
            messagebox.showinfo("Success","Welcome to our System")
            self.HotelManagementSystem()
        else: 
            messagebox.showerror("Invalid","Invalid Username or Password")
            
    def HotelManagementSystem(self):
        self.new_window=Toplevel(self.root)
        self.app=HotelManagementSystem(self.new_window)
            
     
            
    
            



    

    
            
        
        
        
        
        
if __name__ == "__main__":
    root= Tk()
    hmapp=login_window(root)
    root.mainloop()
