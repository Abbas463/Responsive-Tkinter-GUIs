import tkinter as tk

win = tk.Tk()

frame1 = tk.Frame(win)
frame2 = tk.Frame(win)

label1 = tk.Label(frame1, text="Label 1")
entry1 = tk.Entry(frame1)

label2 = tk.Label(frame1, text="Label 2")
entry2 = tk.Entry(frame1)
label3 = tk.Label(frame1, text="Label 3")
text1 = tk.Text(frame1, width=20, height=5)
button1 = tk.Button(frame1, text="Button 1")

label1.pack()
entry1.pack()
label2.pack()
entry2.pack()
label3.pack()
text1.pack()
button1.pack()


label4 = tk.Label(frame2, text="Label 4")
text2 = tk.Text(frame2, width=20, height=10)
button2 = tk.Button(frame2, text="Button 2")

label4.pack()
text2.pack()
button2.pack()

frame1.pack(side=tk.LEFT)
frame2.pack(side=tk.LEFT)

win.mainloop()