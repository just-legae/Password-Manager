import tkinter
from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

nr_letters = random.randint(8, 10)
nr_symbols = random.randint(2, 4)
nr_numbers = random.randint(2, 4)

password_letters = [random.choice(letters) for char in range(nr_letters)]
password_symbols = [random.choice(symbols) for smbls in range(nr_symbols)]
password_numbers = [random.choice(numbers) for nums in range(nr_numbers)]

password_list = password_letters + password_symbols + password_numbers

generated_password = "".join(password_list)

def generate_password():
    password_input.insert(0, generated_password)
    pyperclip.copy(generated_password)

# ---------------------------- SEARCH FUNCTION ----------------------------- #
def search():
    with open("data.json", mode="r") as file:
        info = json.load(file)
    try:
        print(info[website_input.get()])
    except KeyError:
        print("Website does not exist")
    else:
        messagebox.showinfo(title=website_input.get(), message=f"Email: {info[website_input.get()]["email"]} \nPassword: {info[website_input.get()]["password"]}")

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_details():
    website_info = website_input.get()
    email_info = email_username_input.get()
    password_info = password_input.get()
    new_data = {
        website_info: {
            "email": email_info,
            "password": password_info
        }
    }

    if len(website_info) == 0 or len(password_info) == 0:
        messagebox.showerror(title="Oops", message="Please don't leave any fields empty")
    else:
        is_ok = messagebox.askokcancel(title="Account Details?", message=f"Save these details?: \nWebsite: {website_info} \nEmail: {email_info} \nPassword: {password_info} ")

        if is_ok:
            try:
                with open("data.json", mode="r") as file:
                    data = json.load(file)
                    data.update(new_data)
            except FileNotFoundError:
                with open("data.json", mode="w") as file:
                    pass
            except json.decoder.JSONDecodeError:
                with open("data.json", mode="w") as file:
                    json.dump(new_data, file, indent=2)
            else:
                with open("data.json", mode="w") as file:
                    json.dump(data, file, indent=2)
            finally:
                website_input.delete(0, END)
                password_input.delete(0, END)

# ---------------------------- UI SETUP ------------------------------- #
window = tkinter.Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = tkinter.Canvas(width=200, height=200, highlightthickness=0)
my_pass_image = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=my_pass_image)
canvas.grid(column=1, row=0)

website = tkinter.Label(text="Website:")
website.grid(column=0, row=1)
website_input = tkinter.Entry(width=35)
website_input.focus()
website_input.grid(column=1, row=1, columnspan=2, sticky="EW")

email_username = tkinter.Label(text="Email/Username:")
email_username.grid(column=0, row=2)
email_username_input = tkinter.Entry(width=35)
email_username_input.insert(0, "example@gmail.com")
email_username_input.grid(column=1, row=2, columnspan=2, sticky="EW")

password = tkinter.Label(text="Password:")
password.grid(column=0, row=3)
password_input = tkinter.Entry(width=32)
password_input.grid(column=1, row=3, sticky="W")

search_button = tkinter.Button(text="Search", highlightthickness=0, command=search)
search_button.grid(column=2, row=1, sticky="EW")
password_button = tkinter.Button(text="Generate Password", highlightthickness=0, command=generate_password)
password_button.grid(column=2, row=3, sticky="EW")

add_button = tkinter.Button(text="Add", highlightthickness=0, width=36, command=save_details)
add_button.grid(column=1, row=4, columnspan=2, sticky="EW")

window.mainloop()
