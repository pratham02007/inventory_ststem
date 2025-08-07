from tkinter import *
from tkinter import ttk
from employees import employee_form
from supplier import supplier_form


    

#GUI Part
root = Tk()
root.title("Dashboard")
root.geometry("1520x820+0+0")
root.resizable(0,0) #this for unable the maximize screen
root.config(bg="white")
bgimage = PhotoImage(file="images\inventory.png")
titlelable = Label(root,image=bgimage, compound=LEFT, text = " Inventory Management System", font = ("times new roman", 40, "bold"), bg="#010c48", fg ="white", anchor="w", padx=20)
titlelable.place(x=0, y=0, relwidth = 1)


logout_button = Button(root , text = "Logout", font = ("times new roman", 20 , "bold"), fg="#010c48", cursor="hand2" )
logout_button.place(x=1290, y = 10)

subtitlelabel = Label(root , text = "Welcome Admin\t\t Date : 01-08-2025\t\t Time : 06:41:01 pm", font=("times new roman" , 15), bg="#4d636d", fg= "white" )
subtitlelabel.place(x=0, y=70, relwidth=1)

# Left Frame buttons 


leftframe = Frame(root)
leftframe.place(x=0, y=102, width=200, height=714)

logoimage= PhotoImage(file="images\checklist.png")
imagelabel = Label(leftframe, image = logoimage)
imagelabel.pack()


menulabel = Label(leftframe, text = "Menu", font=("times new roman", 20), bg="#009688")
menulabel.pack(fill=X)

emp_img = PhotoImage(file='images\emp.png')
emp_button = Button(leftframe,image=emp_img, compound=LEFT, text = " Employees", font = ("times new roman", 20, "bold"), anchor="w", padx=10, command = lambda : employee_form(root), cursor="hand2")
emp_button.pack(fill=X)


supply_img = PhotoImage(file='images\supply.png')
supply_button = Button(leftframe,image=supply_img , compound=LEFT, text = " Supplier", font = ("times new roman", 20, "bold"), anchor="w", padx=10, cursor="hand2", command= lambda: supplier_form(root))
supply_button.pack(fill=X)


category_img = PhotoImage(file='images\category.png')
category_button = Button(leftframe,image=category_img, compound=LEFT, text = " Categories", font = ("times new roman", 20, "bold"), anchor="w", padx=10, cursor="hand2")
category_button.pack(fill=X)


product_img = PhotoImage(file='images\product.png')
product_button = Button(leftframe,image=product_img, compound=LEFT, text = " Product", font = ("times new roman", 20, "bold"), anchor="w", padx=10, cursor="hand2")
product_button.pack(fill=X)


sales_img = PhotoImage(file='images\sales.png')
sales_button = Button(leftframe,image=sales_img, compound=LEFT, text = " Sales", font = ("times new roman", 20, "bold"), anchor="w", padx=10, cursor="hand2")
sales_button.pack(fill=X)


exit_img = PhotoImage(file='images\exit.png')
exit_button = Button(leftframe,image=exit_img, compound=LEFT, text = " Exit", font = ("times new roman", 20, "bold"), anchor="w", padx=10 , cursor="hand2")
exit_button.pack(fill=X)

# Home 

emp_frame=Frame(root, bg="#2c3e50", bd=3, relief=RIDGE)
emp_frame.place(x=400, y=180,height=170, width=280)
total_emp_icon = PhotoImage(file="images\employee.png")
total_emp_icon_label = Label(emp_frame, image=total_emp_icon, bg="#2c3e50")
total_emp_icon_label.pack(pady = 10)

total_emp_label = Label(emp_frame, text = "Total Employees", bg="#2c3e50", fg="white", font=("SF Pro Text Medium", 15, "bold"))
total_emp_label.pack()

total_emp_count_label = Label(emp_frame, text = "0", bg="#2c3e50", fg="white", font=("SF Pro Text Medium", 30, "bold"))
total_emp_count_label.pack()



sup_frame=Frame(root, bg="#8e44ad", bd=3, relief=RIDGE)
sup_frame.place(x=900, y=180,height=170, width=280)
total_sup_icon = PhotoImage(file="images\supplier.png")
total_sup_icon_label = Label(sup_frame, image=total_sup_icon, bg="#8e44ad")
total_sup_icon_label.pack(pady = 10)

total_sup_label = Label(sup_frame, text = "Total Suppliers", bg="#8e44ad", fg="white", font=("SF Pro Text Medium", 15, "bold"))
total_sup_label.pack()

total_sup_count_label = Label(sup_frame, text = "0", bg="#8e44ad", fg="white", font=("SF Pro Text Medium", 30, "bold"))
total_sup_count_label.pack()




cate_frame=Frame(root, bg="#27ae60", bd=3, relief=RIDGE)
cate_frame.place(x=400, y=400,height=170, width=280)
total_cate_icon = PhotoImage(file="images\category1.png")
total_cate_icon_label = Label(cate_frame, image=total_cate_icon, bg="#27ae60")
total_cate_icon_label.pack(pady = 10)

total_cate_label = Label(cate_frame, text = "Total Categories", bg="#27ae60", fg="white", font=("SF Pro Text Medium", 15, "bold"))
total_cate_label.pack()

total_cate_count_label = Label(cate_frame, text = "0", bg="#27ae60", fg="white", font=("SF Pro Text Medium", 30, "bold"))
total_cate_count_label.pack()




prod_frame=Frame(root, bg="#2c3e50", bd=3, relief=RIDGE)
prod_frame.place(x=900, y=400,height=170, width=280)
total_prod_icon = PhotoImage(file="images\prod.png")
total_prod_icon_label = Label(prod_frame, image=total_prod_icon, bg="#2c3e50")
total_prod_icon_label.pack(pady = 10)

total_prod_label = Label(prod_frame, text = "Total Products", bg="#2c3e50", fg="white", font=("SF Pro Text Medium", 15, "bold"))
total_prod_label.pack()

total_prod_count_label = Label(prod_frame, text = "0", bg="#2c3e50", fg="white", font=("SF Pro Text Medium", 30, "bold"))
total_prod_count_label.pack()



sales_frame=Frame(root, bg="#e74c3c", bd=3, relief=RIDGE)
sales_frame.place(x=650, y=625,height=170, width=280)
total_sales_icon = PhotoImage(file="images\sale.png")
total_sales_icon_label = Label(sales_frame, image=total_sales_icon, bg="#e74c3c")
total_sales_icon_label.pack(pady=10)

total_sales_label = Label(sales_frame, text = "Total Sales", bg="#e74c3c", fg="white", font=("SF Pro Text Medium", 15, "bold"))
total_sales_label.pack()

total_sales_count_label = Label(sales_frame, text = "0", bg="#e74c3c", fg="white", font=("SF Pro Text Medium", 30, "bold"))
total_sales_count_label.pack()

root.mainloop()
