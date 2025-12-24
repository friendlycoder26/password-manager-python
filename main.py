from tkinter import *
from PIL import ImageTk, Image
from tkinter import messagebox
from random import shuffle,randint,choice
import pyperclip
import json
#-----------------------PASSWORD GENERATOR----------------------#
def generate_password():

    letters = [
        'a','b','c','d','e','f','g','h','i','j','k','l','m',
        'n','o','p','q','r','s','t','u','v','w','x','y','z',
        'A','B','C','D','E','F','G','H','I','J','K','L','M',
        'N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
    ]
    numbers = ['0','1','2','3','4','5','6','7','8','9']
    symbols = ['!','@','#','$','%','^','&','*']

    password_letters =[choice(letters) for _ in range(randint(8,10))]
    password_symbols =[choice(symbols) for _ in range(randint(2,4))]
    password_numbers =[choice(numbers) for _ in range(randint(2,4))]

    password_list = password_letters + password_symbols + password_numbers
    shuffle(password_list)
    password = "".join(password_list)
    password_entry.insert(0,password)
    pyperclip.copy(password)

#-----------------------SAVE PASSWORD----------------------#

def save():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    new_data = {
        website:
            {
            "email":email,
            "password":password,
        }
    }
    if len(website) == 0 or len(password) == 0:
        messagebox.showerror(title="Error", message="Please fill all fields")
    else:
        try:
            with open('data.json', 'r') as data_file:
                data = json.load(data_file)
        except (FileNotFoundError,json.decoder.JSONDecodeError):
            data = new_data
        else:
            data.update(new_data)
        finally:
            with open(r"data.json", "w") as data_file:
                json.dump(data, data_file, indent=4)

            website_entry.delete(0, END)
            password_entry.delete(0, END)
#-------------------FIND PASSWORD--------------------------#
def find_password():
    website = website_entry.get().lower().strip()
    if website == "":
        messagebox.showerror(title="Error", message="Please enter a website name")
        return
    try:
        with open('data.json', 'r') as data_file:
            data = json.load(data_file)
    except (FileNotFoundError,json.decoder.JSONDecodeError):
        messagebox.showerror(title="Error", message="Data file is missing or corrupted")
        return
    if website in data:
        email = data[website]["email"]
        password = data[website]["password"]
        messagebox.showinfo(title=website, message=f"email: {email}\npassword: {password}")
    else:
        messagebox.showinfo(title="Not Found", message=f"No details for {website} exist")
#------------------------UI SETUP--------------------------#

window = Tk()
window.title("Password Manager")
window.geometry("500x500")
window.config(padx=50, pady=50)
canvas = Canvas(window, width=200, height=200)
canvas.grid(row=0, column=1)

img = Image.open("lock.png")
img = img.resize((200, 200))
logo_img = ImageTk.PhotoImage(img)
canvas.create_image(100, 100, image=logo_img)

#labels
website_label = Label(window, text="Website")
website_label.grid(row=1, column=0)
email_label = Label(window, text="Email/Username")
email_label.grid(row=2, column=0)
email_label.grid(row=2, column=0)
password_label = Label(window, text="Password")
password_label.grid(row=3, column=0)

#Entries
website_entry = Entry(window,width=35)
website_entry.grid(row=1, column=1)
website_entry.focus()
email_entry = Entry(window,width=35)
email_entry.grid(row=2, column=1)
email_entry.insert(0, "55555@email.com")
password_entry = Entry(window,width=35)
password_entry.grid(row=3, column=1)

#Buttons
generate_password_button = Button(window, text="Generate Password",command=generate_password)
generate_password_button.grid(row=3, column=2)
add_button = Button(window, text="Add",width=30,command=save)
add_button.grid(row=4, column=1)
search_button = Button(window, text="Search",width=15,command=find_password)
search_button.grid(row=1, column=2)
window.mainloop()

window.mainloop()