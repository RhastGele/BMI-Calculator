from tkinter import *

window = Tk()
window.config(width=500, height=500)
window.title("BMI Calculator")
window.config(pady=20)



#height mesajı
height_label = Label(window, text = "Enter your height in meters")
height_label.pack()
height_label.config(padx= 15, pady= 15)

#height entry function



#height entrysi
height_entry = Entry(window)
height_entry.pack()


#weight mesajı
weight_label = Label(window, text = "Enter your weight in kilograms")
weight_label.pack()
weight_label.config(padx= 15, pady= 15)

#weight entrysi
weight_entry = Entry(window)
weight_entry.pack()

def button_clicked():
    global message
    try:
        height_value = float(height_entry.get())
        weight_value = float(weight_entry.get())
        result = weight_value / height_value**2
        if result < 18.5:
            message = f"BMI Indexiniz {result}, çok zayıfsınız..."
        elif 18.5 <= result < 25:
            message = f"BMI Indexiniz {result}, normal kilolusunuz..."
        elif 25 <= result < 29.9:
            message = f"BMI Indexiniz {result}, fazla kilolusunuz..."
        elif 29.9 <= result < 34.9:
            message = f"BMI Indexiniz {result}, 1.derece obeziteniz var..."
        elif 34.9 <= result < 39.9:
            message = f"BMI Indexiniz {result}, 2.derece obeziteniz var..."
        elif result > 39.9:
            message = f"BMI Indexiniz {result}, 3.derece(morbid) obeziteniz var..."
    except:
        message = "LÜTFEN GEÇERLİ DEĞER GİRİN!"

    result_label.config(text = message)

#hesaplama butonu
calculator_button = Button(window, text = "Calculate", command = button_clicked )
calculator_button.pack()
calculator_button.config(padx= 15, pady= 5)


message = ""





result_label = Label(window, text = f"{message}")
result_label.pack()






window.mainloop()