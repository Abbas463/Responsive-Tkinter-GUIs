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

label1.pack(fill='x')
entry1.pack(fill='x')
label2.pack(fill='x')
entry2.pack(fill='x')
label3.pack(fill='x')
text1.pack(fill='both', expand=True)
button1.pack(fill='x')


label4 = tk.Label(frame2, text="Label 4")
text2 = tk.Text(frame2, width=20, height=10)
button2 = tk.Button(frame2, text="Button 2")

label4.pack(fill='x')
text2.pack(fill='both', expand=True)
button2.pack(fill='x')

frame1.pack(side=tk.LEFT, fill='both', expand=True)
frame2.pack(side=tk.LEFT, fill='both', expand=True)

win.mainloop()