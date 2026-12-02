import tkinter as tk

#screen
root=tk.Tk()
root.title('Result Management System')
root.geometry('1350x700+0+0')
root.config(bg='#C0C0C0')
# logo=tk.PhotoImage(file='/Users/agnigiri/RMS/Minimal RMS Graduation Logo.png')


# title
label=tk.Label(root,
               text='Result Manager',
            #    image=logo,
            #    compound='left' ,
               font='Poppins 34 bold',
               bg='#202A44',
               fg='white',
               width=700, 
               anchor='w')
# label.place(x=0,y=0,relwidth=1)
label.pack()


# menu
frame=tk.Frame(root,
                    # x=10,
                    # y=60,
                    height=700,
                    width=60,
                    bg='#202A44'

                    )
frame.pack(side='left',fill='y')

# buttons
course=tk.Button(frame,
                 text='Course',
                 font='Roboto 13',
                 cursor='hand2',
                 bg='black',
                 width=10
                 )
course.pack(pady=20)

student=tk.Button(frame,
                 text='Student',
                 font='Roboto 13',
                 bg='black',
                 cursor='hand2',
                 width=10
                 )
student.pack(pady=20)

result=tk.Button(frame,
                 text='Result',
                 bg='black',
                 font='Roboto 13',
                 cursor='hand2',
                 width=10
                 )
result.pack(pady=20)

Resultcheck =tk.Button(frame,
                 text='Check Result',
                 bg='black',
                 font='Roboto 13',
                 cursor='hand2',
                 width=10
                 )
Resultcheck.pack(pady=20)

logout=tk.Button(frame,
                 text='Log Out',
                 font='Roboto 13',
                 cursor='hand2',
                 bg='black',
                 width=10
                 )
logout.pack(pady=20)

exit=tk.Button(frame,
                 text='Exit',
                 font='Roboto 13',
                 cursor='hand2',
                 bg='black',
                 width=10
                 )
exit.pack(pady=20)

# information
stats_frame = tk.Frame(root,bg='#C0C0C0')
stats_frame.pack(pady=20,)

total_student=tk.Label(stats_frame,
               text='Students \n 0',
            #    image=logo,
            #    compound='left' ,
               font='Montserrat 14 ',
               bg='black',
               fg='white',
               width=10, 
               anchor='center')
# label.place(x=0,y=0,relwidth=1)
total_student.pack(side='left',padx=5)

courses=tk.Label(stats_frame,
               text='Courses \n 0',
            #    image=logo,
            #    compound='left' ,
               font='Montserrat 14 ',
               bg='black',
               fg='white',
               width=10, 
               anchor='center')
# label.place(x=0,y=0,relwidth=1)
courses.pack(side="left",padx=5)



# footer
footer=tk.Label(root,
               bg='black')
# label.place(x=0,y=0,relwidth=1)
footer.pack(side='bottom',fill='x')

root.mainloop()