import tkinter as tk
import customtkinter as ctk
from PIL import Image, ImageTk
from tkinter import messagebox
from tkinter import ttk
from tkinter import PhotoImage,Canvas,Frame
import mysql.connector as mc
import webbrowser
import os
# Initialize main window
main = ctk.CTk()
main.title("Login Page")
main.config(bg="white")
main.resizable(True, True)
# PHYSICS
# Placeholder for question and solution images
PQ1_IMAGE_PATH = "P-Q1.png"
PS1_IMAGE_PATH = "P-A1.png"
PQ2_IMAGE_PATH = "P-Q2.png"  # Image path for Question 2
PS2_IMAGE_PATH = "P-A2.png"  # Solution path for Question 2

# Correct answer index (0-based)
CORRECT_ANSWER_INDEX = 3

def check_answer(selected_index):
    if selected_index == CORRECT_ANSWER_INDEX:
        result_label.configure(text="Correct!", text_color="green")
    else:
        result_label.configure(text="Wrong!", text_color="red")
    
    view_solution_button.pack(pady=10)

def view_solution(solution_image_path):
    # Create a new window
    solution_window = tk.Toplevel(main)
    solution_window.title("Solution")
    solution_window.geometry("900x600")
    
    # Load and display the solution image
    solution_image = Image.open(solution_image_path)
    solution_image = solution_image.resize((887,573), Image.LANCZOS)
    solution_photo = ImageTk.PhotoImage(solution_image)
    
    # Create a label to display the image
    solution_label = tk.Label(solution_window, image=solution_photo)
    solution_label.image = solution_photo
    solution_label.pack(pady=20)

def open_question_answer_windowp1():
    # Create a new window for the question-answer functionality
    question_answer_window = tk.Toplevel(main)
    question_answer_window.title("Question 1")
    question_answer_window.geometry("800x600")

    # Load and display the question image
    question_image = Image.open(PQ1_IMAGE_PATH)
    question_image = question_image.resize((884,338), Image.LANCZOS)
    question_photo = ImageTk.PhotoImage(question_image)

    question_label = ctk.CTkLabel(question_answer_window, image=question_photo)
    question_label.image = question_photo
    question_label.pack(pady=20)

    # Create answer buttons
    options = ["7", "8", "9", "10"]
    for i, option in enumerate(options):
        button = ctk.CTkButton(question_answer_window, text=option, command=lambda i=i: check_answer(i))
        button.pack(pady=5)

    # Label to display result (correct/wrong)
    global result_label
    result_label = ctk.CTkLabel(question_answer_window, text="")
    result_label.pack(pady=10)

    # Button to view the solution
    global view_solution_button
    view_solution_button = ctk.CTkButton(question_answer_window, text="View Solution", command=lambda: view_solution(PS1_IMAGE_PATH))

def open_question_answer_windowp2():
    # Create a new window for Question 2
    question_answer_window = tk.Toplevel(main)
    question_answer_window.title("Question 2")
    question_answer_window.geometry("800x600")

    # Load and display the question image for Question 2
    question_image = Image.open(PQ2_IMAGE_PATH)
    question_image = question_image.resize((884,338), Image.LANCZOS)
    question_photo = ImageTk.PhotoImage(question_image)

    question_label = ctk.CTkLabel(question_answer_window, image=question_photo)
    question_label.image = question_photo
    question_label.pack(pady=20)

    # Create answer buttons
    options = ["7", "8", "9", "10"]
    for i, option in enumerate(options):
        button = ctk.CTkButton(question_answer_window, text=option, command=lambda i=i: check_answer(i))
        button.pack(pady=5)

    # Label to display result (correct/wrong)
    global result_label
    result_label = ctk.CTkLabel(question_answer_window, text="")
    result_label.pack(pady=10)

    # Button to view the solution for Question 2
    global view_solution_button
    view_solution_button = ctk.CTkButton(question_answer_window, text="View Solution", command=lambda: view_solution(PS2_IMAGE_PATH))
#CHEMISTRY
# Placeholder for question and solution images
CQ1_IMAGE_PATH = "C-Q1.png"
CS1_IMAGE_PATH = "C-A1.png"
CQ2_IMAGE_PATH = "C-Q2.png"  # Image path for Question 2
CS2_IMAGE_PATH = "C-A2.png"  # Solution path for Question 2

# Correct answer index (0-based)
CORRECT_ANSWER_INDEX = 3

def check_answer(selected_index):
    if selected_index == CORRECT_ANSWER_INDEX:
        result_label.configure(text="Correct!", text_color="green")
    else:
        result_label.configure(text="Wrong!", text_color="red")
    
    view_solution_button.pack(pady=10)

def view_solution(solution_image_path):
    # Create a new window
    solution_window = tk.Toplevel(main)
    solution_window.title("Solution")
    solution_window.geometry("900x600")
    
    # Load and display the solution image
    solution_image = Image.open(solution_image_path)
    solution_image = solution_image.resize((887,573), Image.LANCZOS)
    solution_photo = ImageTk.PhotoImage(solution_image)
    
    # Create a label to display the image
    solution_label = tk.Label(solution_window, image=solution_photo)
    solution_label.image = solution_photo
    solution_label.pack(pady=20)

def open_question_answer_windowc1():
    # Create a new window for the question-answer functionality
    question_answer_window = tk.Toplevel(main)
    question_answer_window.title("Question 1")
    question_answer_window.geometry("800x600")

    # Load and display the question image
    question_image = Image.open(CQ1_IMAGE_PATH)
    question_image = question_image.resize((884,338), Image.LANCZOS)
    question_photo = ImageTk.PhotoImage(question_image)

    question_label = ctk.CTkLabel(question_answer_window, image=question_photo)
    question_label.image = question_photo
    question_label.pack(pady=20)

    # Create answer buttons
    options = ["7", "8", "9", "10"]
    for i, option in enumerate(options):
        button = ctk.CTkButton(question_answer_window, text=option, command=lambda i=i: check_answer(i))
        button.pack(pady=5)

    # Label to display result (correct/wrong)
    global result_label
    result_label = ctk.CTkLabel(question_answer_window, text="")
    result_label.pack(pady=10)

    # Button to view the solution
    global view_solution_button
    view_solution_button = ctk.CTkButton(question_answer_window, text="View Solution", command=lambda: view_solution(CS1_IMAGE_PATH))

def open_question_answer_windowc2():
    # Create a new window for Question 2
    question_answer_window = tk.Toplevel(main)
    question_answer_window.title("Question 2")
    question_answer_window.geometry("800x600")

    # Load and display the question image for Question 2
    question_image = Image.open(CQ2_IMAGE_PATH)
    question_image = question_image.resize((884,338), Image.LANCZOS)
    question_photo = ImageTk.PhotoImage(question_image)

    question_label = ctk.CTkLabel(question_answer_window, image=question_photo)
    question_label.image = question_photo
    question_label.pack(pady=20)

    # Create answer buttons
    options = ["7", "8", "9", "10"]
    for i, option in enumerate(options):
        button = ctk.CTkButton(question_answer_window, text=option, command=lambda i=i: check_answer(i))
        button.pack(pady=5)

    # Label to display result (correct/wrong)
    global result_label
    result_label = ctk.CTkLabel(question_answer_window, text="")
    result_label.pack(pady=10)

    # Button to view the solution for Question 2
    global view_solution_button
    view_solution_button = ctk.CTkButton(question_answer_window, text="View Solution", command=lambda: view_solution(CS2_IMAGE_PATH))


#MATHAMATICS
# Placeholder for question and solution images
MQ1_IMAGE_PATH = "M-Q1.png"
MS1_IMAGE_PATH = "M-A1.png"
MQ2_IMAGE_PATH = "M-Q2.png"  # Image path for Question 2
MS2_IMAGE_PATH = "M-A2.png"  # Solution path for Question 2

# Correct answer index (0-based)
CORRECT_ANSWER_INDEX = 3

def check_answer(selected_index):
    if selected_index == CORRECT_ANSWER_INDEX:
        result_label.configure(text="Correct!", text_color="green")
    else:
        result_label.configure(text="Wrong!", text_color="red")
    
    view_solution_button.pack(pady=10)

def view_solution(solution_image_path):
    # Create a new window
    solution_window = tk.Toplevel(main)
    solution_window.title("Solution")
    solution_window.geometry("900x600")
    
    # Load and display the solution image
    solution_image = Image.open(solution_image_path)
    solution_image = solution_image.resize((887,573), Image.LANCZOS)
    solution_photo = ImageTk.PhotoImage(solution_image)
    
    # Create a label to display the image
    solution_label = tk.Label(solution_window, image=solution_photo)
    solution_label.image = solution_photo
    solution_label.pack(pady=20)

def open_question_answer_windowm1():
    # Create a new window for the question-answer functionality
    question_answer_window = tk.Toplevel(main)
    question_answer_window.title("Question 1")
    question_answer_window.geometry("800x600")

    # Load and display the question image
    question_image = Image.open(MQ1_IMAGE_PATH)
    question_image = question_image.resize((884,338), Image.LANCZOS)
    question_photo = ImageTk.PhotoImage(question_image)

    question_label = ctk.CTkLabel(question_answer_window, image=question_photo)
    question_label.image = question_photo
    question_label.pack(pady=20)

    # Create answer buttons
    options = ["7", "8", "9", "10"]
    for i, option in enumerate(options):
        button = ctk.CTkButton(question_answer_window, text=option, command=lambda i=i: check_answer(i))
        button.pack(pady=5)

    # Label to display result (correct/wrong)
    global result_label
    result_label = ctk.CTkLabel(question_answer_window, text="")
    result_label.pack(pady=10)

    # Button to view the solution
    global view_solution_button
    view_solution_button = ctk.CTkButton(question_answer_window, text="View Solution", command=lambda: view_solution(MS1_IMAGE_PATH))

def open_question_answer_windowm2():
    # Create a new window for Question 2
    question_answer_window = tk.Toplevel(main)
    question_answer_window.title("Question 2")
    question_answer_window.geometry("800x600")

    # Load and display the question image for Question 2
    question_image = Image.open(MQ2_IMAGE_PATH)
    question_image = question_image.resize((884,338), Image.LANCZOS)
    question_photo = ImageTk.PhotoImage(question_image)

    question_label = ctk.CTkLabel(question_answer_window, image=question_photo)
    question_label.image = question_photo
    question_label.pack(pady=20)

    # Create answer buttons
    options = ["7", "8", "9", "10"]
    for i, option in enumerate(options):
        button = ctk.CTkButton(question_answer_window, text=option, command=lambda i=i: check_answer(i))
        button.pack(pady=5)

    # Label to display result (correct/wrong)
    global result_label
    result_label = ctk.CTkLabel(question_answer_window, text="")
    result_label.pack(pady=10)

    # Button to view the solution for Question 2
    global view_solution_button
    view_solution_button = ctk.CTkButton(question_answer_window, text="View Solution", command=lambda: view_solution(MS2_IMAGE_PATH))





# Load show and hide password icons
show_password_icon = ImageTk.PhotoImage(Image.open("show-password-icon-1.jpg").resize((50, 50)))
hide_password_icon = ImageTk.PhotoImage(Image.open("hide-password-icon-1.jpg").resize((50, 50)))

def create_account():
    """Handles the account creation process."""
    new_username = new_usrname_entry.get().strip()
    new_password = new_passwd_entry.get().strip()
    
    if not new_username or not new_password:
        messagebox.showerror(title="Input Error", message="Please enter both username and password.")
        return

    try:
        conl = mc.connect(host="localhost", user="root", password="Password", database="login")
        cursor = conl.cursor()
        
        # Check if username already exists
        cursor.execute('SELECT * FROM logindet WHERE username = %s', (new_username,))
        if cursor.fetchone():
            messagebox.showerror(title="Error", message="Username already exists.")
            return

        # Insert new user into the database
        cursor.execute('INSERT INTO logindet (username, passowrd) VALUES (%s, %s)', (new_username, new_password))
        conl.commit()
        messagebox.showinfo(title="Success", message="Account created successfully!")

        # Clear input fields
        new_usrname_entry.delete(0, tk.END)
        new_passwd_entry.delete(0, tk.END)

    except mc.Error as e:
        messagebox.showerror(title="Database Error", message=f"Error: {e}")

    finally:
        if conl.is_connected():
            cursor.close()
            conl.close()

def open_create_account_window():
    """Opens the account creation window."""
    create_account_window = ctk.CTkToplevel(main)
    create_account_window.title("Create Account")
    create_account_window.config(bg="white")
    create_account_window.resizable(True, True)

    global new_usrname_entry, new_passwd_entry, show_password_button

    new_usrname_entry = ctk.CTkEntry(create_account_window,text_color="white", placeholder_text="New Username",bg_color="white", fg_color="black",
                                       placeholder_text_color="white", font=("", 16, "bold"), width=200,
                                       corner_radius=15, height=45)
    new_usrname_entry.pack(pady=10)

    new_passwd_entry = ctk.CTkEntry(create_account_window,text_color="white", placeholder_text="New Password", fg_color="black",bg_color="white",
                                      placeholder_text_color="white", font=("", 16, "bold"), width=200,
                                      corner_radius=15, height=45, show="*")
    new_passwd_entry.pack(pady=10)

    show_password_button = ctk.CTkButton(create_account_window, text="", image=show_password_icon,
                                          command=toggle_password,bg_color="white" ,fg_color="white", width=30)
    show_password_button.pack(side="right", padx=(0, 10))

    create_btn = ctk.CTkButton(create_account_window, text="Create Account",font=("arial black",15),bg_color="white", command=create_account, fg_color="#FF1493")
    create_btn.pack(pady=20)

def toggle_password():
    """Toggles the visibility of the password field."""
    if new_passwd_entry.cget('show') == '':
        new_passwd_entry.configure(show='*')
        show_password_button.configure(image=show_password_icon)
    else:
        new_passwd_entry.configure(show='')
        show_password_button.configure(image=hide_password_icon)

def login():
    """Handles the user login process."""
    username = usrname_entry.get()
    password = passwd_entry.get()
    
    try:
        conl = mc.connect(host="localhost", user="root", password="Password", database="login")
        cursor = conl.cursor()

        cursor.execute('SELECT passowrd FROM logindet WHERE username = %s', (username,))
        result = cursor.fetchone()

        if result and result[0] == password:
            messagebox.showinfo(title="Login Success", message="You successfully logged in.")
            open_welcome_window()
        else:
            messagebox.showerror(title="Error", message="User ID or Password is incorrect")
    except mc.Error as e:
        messagebox.showerror(title="Database Error", message=f"Error: {e}")
    finally:
        if conl.is_connected():
            cursor.close()
            conl.close()

def open_welcome_window():
    """Opens the welcome window after successful login."""
    main1 = ctk.CTkToplevel(main)
    main1.title("Welcome To STEP INSTITUTE")
    main1.config(bg="white")
    main1.resizable(True, True)

    canvas_frame = ctk.CTkFrame(main1)
    canvas_frame.pack(fill="both", expand=True)
    
    canvas = ctk.CTkCanvas(canvas_frame, bg="white")
    scrollbar = ctk.CTkScrollbar(canvas_frame, orientation="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)
    
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)
    
    scrollable_frame = ctk.CTkFrame(canvas, fg_color="white", bg_color="white")
    scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

    nav_bar = ctk.CTkFrame(scrollable_frame, fg_color="blue", bg_color="white", height=35, width=350)
    nav_bar.grid(row=0, column=0, columnspan=4)

    lg_img = ctk.CTkImage(dark_image=Image.open("step logo.png"), size=(113, 60))
    lg_lab = ctk.CTkLabel(scrollable_frame, image=lg_img, text="")
    lg_lab.grid(row=0, column=0, sticky="w")
    # Function to handle Home button click
    def on_home_button_click():
        print("Home button clicked")

    # Function to handle About Us button click
    def on_about_button_click():
        print("About Us button clicked")

    # Function to handle Contact Us button click
    def on_contact_button_click():
        print("Contact Us button clicked")


    home_button = ctk.CTkButton(nav_bar, text="Home", command=lambda: [on_home_button_click()], fg_color="#FF1493", hover_color="pink")
    home_button.grid(row=0, column=1, padx=10, pady=10)

    about_button = ctk.CTkButton(nav_bar, text="About Us", command=lambda: [on_about_button_click()], fg_color="#FF1493", hover_color="pink")
    about_button.grid(row=0, column=2, padx=10, pady=10)

    contact_button = ctk.CTkButton(nav_bar, text="Contact Us", command=lambda: [on_contact_button_click()], fg_color="#FF1493", hover_color="pink")
    contact_button.grid(row=0, column=3, padx=10, pady=10)
    # Image input
    bg_img = ctk.CTkImage(dark_image=Image.open("home page image.png"),size=(1280, 350))
    bg_lab = ctk.CTkLabel(scrollable_frame, image=bg_img, text="")
    bg_lab.grid(row=1, column=0, columnspan=4, pady=20)

    # Message input
    frame1 = ctk.CTkFrame(scrollable_frame, fg_color="#ffc0cb", bg_color="white", corner_radius=20)
    frame1.grid(row=2, column=2, padx=10, pady=10, sticky='w')
    title = ctk.CTkLabel(frame1, text="Choose a Subject!", text_color="black", font=("", 25, "bold"))
    title.grid(row=0, column=0, sticky="nw", pady=10, padx=10)

        #subject windows
#PHYSICS
    def open_phy_window():
        phy_window = tk.Toplevel(main)
        phy_window.config(bg="white")
        phy_window.title("PHYSICS")
        phy_window.geometry("800x600")

    # Question 1 button
        q1frame = ctk.CTkFrame(phy_window)
        q1frame.pack(pady=20)
        question1_button = ctk.CTkButton(q1frame, text="Question 1", command=open_question_answer_windowp1)
        question1_button.pack(pady=10)
    
    # Question 2 button
        q2frame = ctk.CTkFrame(phy_window)
        q2frame.pack(pady=30)
        question2_button = ctk.CTkButton(q2frame, text="Question 2", command=open_question_answer_windowp2)
        question2_button.pack(pady=10)

    # Revise button for PDF viewer
        revframe = ctk.CTkFrame(phy_window)
        revframe.pack(pady=40)
        rev_button = ctk.CTkButton(revframe, text="REVISE", command=open_phyrevision_window)
        rev_button.pack(pady=10)

#CHEMISTRY
    def open_chem_window():
        chem_window = tk.Toplevel(main)
        chem_window.config(bg="white")
        chem_window.title("CHEMISTRY")
        chem_window.geometry("800x600")

    # Question 1 button
        q1frame = ctk.CTkFrame(chem_window)
        q1frame.pack(pady=20)
        question1_button = ctk.CTkButton(q1frame, text="Question 1", command=open_question_answer_windowc1)
        question1_button.pack(pady=10)
    
    # Question 2 button
        q2frame = ctk.CTkFrame(chem_window)
        q2frame.pack(pady=30)
        question2_button = ctk.CTkButton(q2frame, text="Question 2", command=open_question_answer_windowc2)
        question2_button.pack(pady=10)

    # Revise button for PDF viewer
        revframe = ctk.CTkFrame(chem_window)
        revframe.pack(pady=40)
        rev_button = ctk.CTkButton(revframe, text="REVISE", command=open_chemrevision_window)
        rev_button.pack(pady=10)
#MATHAMATICS
    def open_math_window():
        math_window = tk.Toplevel(main)
        math_window.config(bg="white")
        math_window.title("MATHAMATICS")
        math_window.geometry("800x600")

    # Question 1 button
        q1frame = ctk.CTkFrame(math_window)
        q1frame.pack(pady=20)
        question1_button = ctk.CTkButton(q1frame, text="Question 1", command=open_question_answer_windowm1)
        question1_button.pack(pady=10)
    
    # Question 2 button
        q2frame = ctk.CTkFrame(math_window)
        q2frame.pack(pady=30)
        question2_button = ctk.CTkButton(q2frame, text="Question 2", command=open_question_answer_windowm2)
        question2_button.pack(pady=10)

    # Revise button for PDF viewer
        revframe = ctk.CTkFrame(math_window)
        revframe.pack(pady=40)
        rev_button = ctk.CTkButton(revframe, text="REVISE", command=open_mathrevision_window)
        rev_button.pack(pady=10)


          # Subject frames in home page for buttons
    phyframe = ctk.CTkFrame(scrollable_frame, fg_color='#f70d90', bg_color='white', corner_radius=20)
    phyframe = ctk.CTkFrame(scrollable_frame, fg_color='#f70d90', bg_color='white', height=100, width=100, corner_radius=20)
    phyframe.grid(row=3, column=0, padx=30, pady=0,sticky='w')
    physics_button = ctk.CTkButton(phyframe, text="    PHYSICS    ", command=open_phy_window, fg_color='blue', hover_color="pink",font=("calibri body", 16, "bold"))
    physics_button.grid(row=3, column=0, sticky="nwe", pady=30, padx=10)
    
    chemframe = ctk.CTkFrame(scrollable_frame, fg_color='#f70d90', bg_color='white', corner_radius=20)
    chemframe = ctk.CTkFrame(scrollable_frame, fg_color='#f70d90', bg_color='white', height=150, width=100, corner_radius=20)
    chemframe.grid(row=3, column=2, padx=20, pady=10,sticky="w")
    chemistry_button = ctk.CTkButton(chemframe, text="    CHEMISTRY    ", command=open_chem_window, fg_color='blue', hover_color="pink",font=("calibri body", 16, "bold"))
    chemistry_button.grid(row=3, column=2, sticky="nwe", pady=30, padx=10)
    
    mathframe = ctk.CTkFrame(scrollable_frame, fg_color='#f70d90', bg_color='white', corner_radius=20)
    mathframe = ctk.CTkFrame(scrollable_frame, fg_color='#f70d90', bg_color='white', height=150, width=100, corner_radius=20)
    mathframe.grid(row=3, column=3, padx=20, pady=10, sticky='w')
    math_button = ctk.CTkButton(mathframe, text="MATHEMATICS", command=open_math_window, fg_color='blue', hover_color="pink",font=("calibri body", 16, "bold"))
    math_button.grid(row=3, column=2, sticky="nwe",pady=30, padx=10)

#PDF viewer
    #PHYSICS
def open_pdf_phy(file_path):
    """Opens the specified PDF file if it exists."""
    if os.path.isfile(file_path):
        webbrowser.open_new(file_path)
    else:
        messagebox.showerror("File Error", f"File not found: {file_path}")

def open_phyrevision_window():
    """Creates the Revision window to list available PDF resources."""
    revision_window = tk.Toplevel(main)
    revision_window.config(bg="white")
    revision_window.title("REVISION")
    revision_window.geometry("800x600")

    # Paths to your PDF files
    pdf_file_paths = [("11P 4 Forces and Laws of Motion", "11P 4 Forces and Laws of Motion.pdf"),
                      ("11P 5 Work  Energy and Power", "11P 5 Work  Energy and Power.pdf")]

    # Load and resize an image for the PDF icon
    pdf_icon = None
    file = "pdf_icon.png"  # Replace with your icon image file
    if os.path.isfile(file):
        original_icon = Image.open(file)
        original_icon = original_icon.resize((50, 50), Image.LANCZOS)
        pdf_icon = ImageTk.PhotoImage(original_icon)
    else:
        messagebox.showerror("File Error", "PDF icon not found!")
        return

    # Display each PDF file with an icon and a button
    for i, (pdf_name, pdf_path) in enumerate(pdf_file_paths):
        icon_label = tk.Label(revision_window, image=pdf_icon)
        icon_label.grid(row=i * 2, column=0, padx=5, pady=5, sticky="w")

        pdf_name_button = tk.Button(revision_window, text=pdf_name, 
                                    command=lambda path=pdf_path: open_pdf_phy(path), font=("", 12, "bold"))
        pdf_name_button.grid(row=i * 2, column=1, padx=5, pady=5, sticky="w")

        separator = ttk.Separator(revision_window, orient="horizontal")
        separator.grid(row=i * 2 + 1, column=0, columnspan=2, sticky="ew", padx=5, pady=5)

    #CHEMISTRY
def open_pdf_chem(file_path):
    """Opens the specified PDF file if it exists."""
    if os.path.isfile(file_path):
        webbrowser.open_new(file_path)
    else:
        messagebox.showerror("File Error", f"File not found: {file_path}")

def open_chemrevision_window():
    """Creates the Revision window to list available PDF resources."""
    revision_window = tk.Toplevel(main)
    revision_window.config(bg="white")
    revision_window.title("REVISION")
    revision_window.geometry("800x600")

    # Paths to your PDF files
    pdf_file_paths = [("12C 20 Solutions and Colligative Properties", "12C 20 Solutions and Colligative Properties.pdf"),
                      ("12C 24 Carboxylic Acid and Derivatives", "12C 24 Carboxylic Acid and Derivatives.pdf")]

    # Load and resize an image for the PDF icon
    pdf_icon = None
    file = "pdf_icon.png"  # Replace with your icon image file
    if os.path.isfile(file):
        original_icon = Image.open(file)
        original_icon = original_icon.resize((50, 50), Image.LANCZOS)
        pdf_icon = ImageTk.PhotoImage(original_icon)
    else:
        messagebox.showerror("File Error", "PDF icon not found!")
        return

    # Display each PDF file with an icon and a button
    for i, (pdf_name, pdf_path) in enumerate(pdf_file_paths):
        icon_label = tk.Label(revision_window, image=pdf_icon)
        icon_label.grid(row=i * 2, column=0, padx=5, pady=5, sticky="w")

        pdf_name_button = tk.Button(revision_window, text=pdf_name, 
                                    command=lambda path=pdf_path: open_pdf_chem(path), font=("", 12, "bold"))
        pdf_name_button.grid(row=i * 2, column=1, padx=5, pady=5, sticky="w")

        separator = ttk.Separator(revision_window, orient="horizontal")
        separator.grid(row=i * 2 + 1, column=0, columnspan=2, sticky="ew", padx=5, pady=5)

    #MATHAMATICS

def open_pdf_math(file_path):
    """Opens the specified PDF file if it exists."""
    if os.path.isfile(file_path):
        webbrowser.open_new(file_path)
    else:
        messagebox.showerror("File Error", f"File not found: {file_path}")

def open_mathrevision_window():
    """Creates the Revision window to list available PDF resources."""
    revision_window = tk.Toplevel(main)
    revision_window.config(bg="white")
    revision_window.title("REVISION")
    revision_window.geometry("800x600")

    # Paths to your PDF files
    pdf_file_paths = [("11M 4 Binomial Theorem-1", "11M 4 Binomial Theorem-1.pdf"),
                      ("11M 3 Sequences and Series", "11M 3 Sequences and Series.pdf")]

    # Load and resize an image for the PDF icon
    pdf_icon = None
    file = "pdf_icon.png"  # Replace with your icon image file
    if os.path.isfile(file):
        original_icon = Image.open(file)
        original_icon = original_icon.resize((50, 50), Image.LANCZOS)
        pdf_icon = ImageTk.PhotoImage(original_icon)
    else:
        messagebox.showerror("File Error", "PDF icon not found!")
        return

    # Display each PDF file with an icon and a button
    for i, (pdf_name, pdf_path) in enumerate(pdf_file_paths):
        icon_label = tk.Label(revision_window, image=pdf_icon)
        icon_label.grid(row=i * 2, column=0, padx=5, pady=5, sticky="w")

        pdf_name_button = tk.Button(revision_window, text=pdf_name, 
                                    command=lambda path=pdf_path: open_pdf_math(path), font=("", 12, "bold"))
        pdf_name_button.grid(row=i * 2, column=1, padx=5, pady=5, sticky="w")

        separator = ttk.Separator(revision_window, orient="horizontal")
        separator.grid(row=i * 2 + 1, column=0, columnspan=2, sticky="ew", padx=5, pady=5)





# Link the "Create Account" label to open the account creation window
def on_create_account_label_click(event):
    open_create_account_window()


# Toggle password visibility for login
def toggle_login_password():
    """Toggles the visibility of the password field."""
    if passwd_entry.cget('show') == '':
        passwd_entry.configure(show='*')
        show_password_button_login.configure(image=show_password_icon)
    else:
        passwd_entry.configure(show='')
        show_password_button_login.configure(image=hide_password_icon)
# Main window setup
bg_img = ctk.CTkImage(dark_image=Image.open("login page image.png"), size=(500, 500))
bg_lab = ctk.CTkLabel(main, image=bg_img, text="")
bg_lab.grid(row=0, column=0,padx=70,pady=40)

frame1 = ctk.CTkFrame(main, fg_color="#ffc0cb", bg_color="white", height=350, width=300, corner_radius=20)
frame1.grid(row=0, column=1, padx=40,)

# Configure grid weights to center-align the widgets in frame1
frame1.grid_rowconfigure(0, weight=1)  # Title row
frame1.grid_rowconfigure(1, weight=1)  # Username entry
frame1.grid_rowconfigure(2, weight=1)  # Password entry
frame1.grid_rowconfigure(3, weight=1)  # Create Account link
frame1.grid_rowconfigure(4, weight=1)  # Login button row
frame1.grid_columnconfigure(0, weight=1)  # Allow first column to expand (center alignment)

title = ctk.CTkLabel(frame1, text="Welcome To STEP! \nLogin to Account", text_color="black", font=("", 35, "bold"))
title.grid(row=0, column=0, columnspan=2, sticky="n", pady=30, padx=10)  # Positioned at the top center

# Center-align username entry
usrname_entry = ctk.CTkEntry(frame1, text_color="white", placeholder_text="Username", fg_color="black",
                             placeholder_text_color="white", font=("", 16, "bold"), width=200,
                             corner_radius=15, height=45)
usrname_entry.grid(row=1, column=0, columnspan=2, pady=10, sticky="ew", padx=20)  # Sticky "ew" ensures width expansion

# Center-align password entry
passwd_entry = ctk.CTkEntry(frame1, text_color="white",placeholder_text="Password", fg_color="black",
                             placeholder_text_color="white", font=("", 16, "bold"), width=200,
                             corner_radius=15, height=45, show="*")
passwd_entry.grid(row=2, column=0, columnspan=1, pady=20, sticky="ew", padx=20)

# Show/hide password button for login
show_password_button_login = ctk.CTkButton(frame1, text="", image=show_password_icon,
                                           command=toggle_login_password, fg_color="black",bg_color="black", width=30)
show_password_button_login.grid(row=2, column=0, padx=(0, 10), sticky="e")

# Create account link
cr_acc = ctk.CTkLabel(frame1, text="Create Account!", text_color="#FF1493", cursor="hand2", font=("", 20))
cr_acc.grid(row=3, column=0, pady=10)
cr_acc.bind("<Button-1>", on_create_account_label_click)

# Login button
login_btn = ctk.CTkButton(frame1, text="Login", font=("", 15, "bold"), height=40, width=60, fg_color="#FF1493",
                          cursor="hand2", corner_radius=15, command=lambda: [login()])
login_btn.grid(row=4, column=0, columnspan=2, pady=20, sticky="ew", padx=20)

main.mainloop()









