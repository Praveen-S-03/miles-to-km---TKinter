import tkinter

window = tkinter.Tk()
window.title("Mile to Km..")
window.minsize(width=500,height=300)
window.config(padx=20,pady=20)

def button_click():
    user_value = text_box.get()
    int_user_value =int(user_value)
    converted_value = int_user_value * 1.6
    round_value = round(converted_value)
    my_label3.config(text=round_value)
text_box = tkinter.Entry()

text_box.grid(column = 1 ,row = 0)

my_label1= tkinter.Label(text="Miles")
my_label1.grid(column = 2 ,row = 0)

my_label2= tkinter.Label(text="is Equal to")
my_label2.grid(column = 0 ,row = 1)

my_label3= tkinter.Label(text="0 ")
my_label3.grid(column = 1 ,row = 1)

my_label4= tkinter.Label(text="KM ")
my_label4.grid(column = 2 ,row = 1)

button = tkinter.Button(text="Calculate",command=button_click)
button.grid(column = 1 ,row = 2)

window.mainloop()