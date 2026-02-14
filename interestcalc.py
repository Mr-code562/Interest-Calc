from tkinter import *

def calculate_interest():
    try:
        p = float(principal_entry.get())
        r = float(rate_entry.get())
        t = float(time_entry.get())

        si = (p*r*t)/100
        ci = p * ((1 + r/100)**t) - p

        si_result.config(text="Simple Interest: £{:.2f}".format(si))
        ci_result.config(text="Compound Interest: £{:.2f}".format(ci))

    except ValueError:
        si_result.config(text="Invalid Input")
        ci_result.config(text="Please Enter Numbers Only.")

root = Tk()
root.title("Interest Calculator App")
root.geometry("400x300")

Label(root, text="Interest Calculator", font=("Arial", 16)).pack(pady=10)

Label(root, text="Principal Amount").pack()
principal_entry = Entry(root)
principal_entry.pack()

Label(root, text="Rate of Interest (%)").pack()
rate_entry = Entry(root)
rate_entry.pack()

Label(root, text="Time Period (Years)").pack()
time_entry = Entry(root)
time_entry.pack()

Button(root, text="Calculate Interest", command=calculate_interest).pack(pady=10)

si_result = Label(root, text="")
si_result.pack()

ci_result = Label(root, text="")
ci_result.pack()

root.mainloop()

