from tkinter import *
import tkinter as tk
from PIL import Image, ImageTk
import mysql.connector
step = 0
user_data = {}

#GUI
root=tk.Tk()
root.geometry("1050x600")
root.config(background="#E0E0E2")
root.title("College Helpdesk Chatbot")
w="white"
g="#18478F"

#INSERTING LOGO
header=tk.Frame(root,height=80)
header.pack(fill="x")
img=Image.open('logo.jpg')
img=img.resize((80,80))
logo=ImageTk.PhotoImage(img)
logo_label=tk.Label(root,image=logo)
logo_label.image=logo
logo_label.place(x=900,y=5)

#SEND BUTTON FUN
def send():
    user_input = e.get().strip().lower()   # convert to lowercase
    txt.insert(END, "\n" + user_input)
    if user_input == 'hi' or user_input == 'hello':
        txt.insert(END, "\nHi, How can I help you?")  
    elif (e.get()=='reopen'):
        txt.insert(END,"\n"+"Admissions are open from June to August. Please visit the college office.\n")
    elif (e.get()=='fees details, pls'):
        txt.insert(END,"\n"+"The fee structure varies by department. Contact the accounts section.\n")
    elif (e.get()=='course available'):
        txt.insert(END,"\n"+"Our college has ECE, CSE, EEE, MECH, BME, IT and AI/DS departments.\n")
    elif (e.get()=='office timing'or e.get()=='timing'):
        txt.insert(END,"\n"+"College office timing is 9:00 AM to 4:30 PM.\n")
    elif (e.get()=='contact'):
        txt.insert(END,"\n"+"You can contact us at htps://www.psnacet.edu.in or call 9876543210.\n")
    elif (e.get()=='bye'):
        txt.insert(END,"\n"+"Thank you! Have a great day 😊\n")
    elif(e.get()=="login"):
        txt.insert(END,"\n"+"Enter your name youer name and click login\n")
    else:
       txt.insert(END,"\n"+"Sorry, I couldn't understand. Please ask about admission, fees, placement or departments.\n")
    e.delete(0,END)

#FEES, ADMISSION, DEPARTMENT BUTTON FUN
def chatbot_admission():
    txt.insert(tk.END,"\n"+"For admission details, Give your name and clik login.\n")

def chatbot_courses():
    txt.insert(tk.END,"\n"+"We offer courses like CSE, ECE, IT, Mech, BME and AI/DS.\n")

def chatbot_fees():
    txt.insert(tk.END,"\n"+"The fee structure depends on the course and category.\n")

#def chatbot_contact():
    #txt.insert(tk.END,"\n"+"You can contact us at contact htps://www.psnacet.edu.in\n\n")

#DATABASE CONNECTION
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="chatbot"
    )
def save_user(name, email, percentage):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (name, email, percentage12) VALUES (%s, %s, %s)",
        (name, email, percentage)
    )
    conn.commit()
    cursor.close()
    conn.close()

#USER DETAILS
def chatbot_contact():
    global step

    login = e.get().strip()
    e.delete(0, "end")

    if not login:
        return

    txt.config(state="normal")
    txt.insert("end", f"{login}\n")

    if step == 0:
        user_data["name"] = login
        txt.insert("end", "Enter your Email ID\n")
        step = 1

    elif step == 1:
        user_data["email"] = login
        txt.insert("end", "Enter your 12th Percentage\n")
        step = 2

    elif step == 2:
        try:
            user_data["percentage"] = float(login)
            save_user(
                user_data["name"],
                user_data["email"],
                user_data["percentage"]
            )
            
            txt.insert("end", "Details saved successfully!\n")
            step = 3
        except ValueError:
            txt.insert("end", "Please enter a valid percentage\n")

    else:
        txt.insert("end", "Pls check your mail,Thank you! Data already stored 😊\n")

    txt.see("end")
    txt.config(state="disabled")


#STATUS BAR(TEXTBAR)
main_frame=tk.Frame(root)
main_frame.pack(fill="both",expand=True)
main_frame.grid_rowconfigure(0,weight=1)
main_frame.grid_columnconfigure(0,weight=1)
txt=tk.Text(main_frame,height=10,background="#FFFFFF",foreground="black",font=(2),cursor="xterm")
txt.grid(row=1,column=0,sticky="ew",padx=30,pady=5)
scroll=tk.Scrollbar(main_frame,command=txt.yview,orient="vertical",width=25)
scroll.grid(row=1,column=1,sticky="ns",pady=5)
txt.config(yscrollcommand=scroll.set)
txt.insert("1.0","Hello! I'm College Helpdesk Chatbot \n")
e=Entry(main_frame,width=150,border=4,relief="ridge")
send=Button(main_frame,text="SEND",command=send,width=10,relief="ridge",bd=5,cursor="hand2").grid(row=2,column=1)
e.grid(row=2,column=0)

#LABELS AND BUTTONS
tk.Label(root,text="PSNA College Of Engineering And Technology",foreground=g,font=("Times New Roman",30,"bold")).place(x=70,y=10)
tk.Label(root,text="An Educated Mind Builds A Better World!",foreground=g,font=("Arial",20,"bold")).place(x=200,y=80)
tk.Button(main_frame,text="Fees",foreground=w,background=g,font=("Arial",20,"normal"),command=chatbot_fees,width=9,bd=6,relief="groove",cursor="hand2").place(x=100,y=100)
tk.Button(main_frame,text="Department",foreground=w,background=g,font=("Arial",20,"normal"),command=chatbot_courses,width=9,bd=6,relief="groove",cursor="hand2").place(x=300,y=100)
tk.Button(main_frame,text="Admission",foreground=w,background=g,font=("Arial",20,"normal"),command=chatbot_admission,bd=6,relief="groove",cursor="hand2").place(x=500,y=100)
tk.Button(main_frame,text="Login",foreground=w,background=g,font=("Arial",20,"normal"),command=chatbot_contact,width=9,bd=6,relief="groove",cursor="hand2").place(x=710,y=100)

root.mainloop()