from tkinter import *
from tkinter import ttk
import string
import random
from PIL import Image , ImageTk

#main window
root = Tk()
root.title("Random Number Generator")
root.geometry("500x500")

#adding an image in background
upload = Image.open("images.jpeg")
upload = upload.resize((500, 500))
bg_image = ImageTk.PhotoImage(upload)

#Display the image in the backgroud
bg_label = Label(root, image=bg_image)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)


#extra function
def generate_number():
    progress.start(20)  # start moving progress bar
    root.after(2000 , show_number)  # wait

#function to generate number
def show_number():
    progress.stop()
    chars = string.digits
    number = ''.join(random.choice(chars) for i in range (8))
    entry.delete(0, END)
    entry.insert(0, number)

#widgets

label = Label(root, text = "👉 Generate Numbers 👈", bg = "magenta")
label.pack(pady = 10)

entry = Entry(root, width = 25, bg = "orange", font = ("Arial", 12))
entry.pack(pady = 5)

button = ttk.Button(root, text = "🥳Generate🥳", command = generate_number)
button.pack(pady = 10)

#progress bar 

progress = ttk.Progressbar(root, orient="horizontal", length=200, mode="determinate")
progress.pack(pady=40)

#main loop
root.mainloop()