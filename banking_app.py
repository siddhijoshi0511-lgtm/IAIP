import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from bank_database import initialize_database

BG = "#F4F7FB"
NAVY = "#0B1F3A"
BLUE = "#1976D2"
DARK_BLUE = "#102A43"
GREEN = "#2E7D32"
RED = "#C62828"
WHITE = "#FFFFFF"
GRAY = "#607D8B"
LIGHT_BLUE = "#E3F2FD"

initialize_database()


def connect_db():
    return sqlite3.connect("bank.db", timeout=10)


def clear_window():
    for widget in window.winfo_children():
        widget.destroy()


def create_account():
    account = account_entry.get().strip()
    name = name_entry.get().strip()
    password = password_entry.get()
    confirm = confirm_entry.get()

    if not account or not name or not password or not confirm:
        messagebox.showerror("Invalid Input", "Please fill all fields.")
        return

    if not account.isdigit() or len(account) != 10:
        messagebox.showerror(
            "Invalid Account Number",
            "Account number must contain exactly 10 digits."
        )
        return

    if not name.replace(" ", "").isalpha():
        messagebox.showerror(
            "Invalid Name",
            "Name must contain only letters and spaces."
        )
        return

    if len(password) < 6:
        messagebox.showerror(
            "Invalid Password",
            "Password must contain at least 6 characters."
        )
        return

    if password != confirm:
        messagebox.showerror(
            "Password Error",
            "Passwords do not match."
        )
        return

    try:
        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO accounts
            (account_number, name, password, balance)
            VALUES (?, ?, ?, ?)
            """,
            (int(account), name, password, 0)
        )

        connection.commit()
        connection.close()

        messagebox.showinfo(
            "Account Created",
            "Account created successfully!"
        )

        account_entry.delete(0, tk.END)
        name_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)
        confirm_entry.delete(0, tk.END)

        show_login()

    except sqlite3.IntegrityError:
        messagebox.showerror(
            "Account Exists",
            "This account number already exists."
        )

    except sqlite3.Error:
        messagebox.showerror(
            "Database Error",
            "Unable to create account."
        )


def login():
    account = login_account.get().strip()
    password = login_password.get()

    if not account or not password:
        messagebox.showerror(
            "Login Error",
            "Please enter account number and password."
        )
        return

    if not account.isdigit() or len(account) != 10:
        messagebox.showerror(
            "Invalid Account",
            "Account number must contain exactly 10 digits."
        )
        return

    try:
        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT account_number, name
            FROM accounts
            WHERE account_number = ? AND password = ?
            """,
            (int(account), password)
        )

        result = cursor.fetchone()
        connection.close()

        if result:
            show_dashboard(result[0], result[1])
        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid account number or password."
            )

    except sqlite3.Error:
        messagebox.showerror(
            "Database Error",
            "Unable to login."
        )


def show_create_account():
    clear_window()

    header = tk.Frame(window, bg=NAVY)
    header.pack(fill="x")

    tk.Label(
        header,
        text="ONLINE BANKING",
        font=("Arial", 25, "bold"),
        bg=NAVY,
        fg=WHITE
    ).pack(pady=(18, 5))

    tk.Label(
        header,
        text="Secure • Simple • Reliable",
        font=("Arial", 10),
        bg=NAVY,
        fg="#BFD7EA"
    ).pack(pady=(0, 18))

    card = tk.Frame(
        window,
        bg=WHITE,
        highlightbackground="#D9E2EC",
        highlightthickness=1
    )
    card.pack(pady=30, padx=45, ipadx=30, ipady=20)

    tk.Label(
        card,
        text="Create Account",
        font=("Arial", 21, "bold"),
        bg=WHITE,
        fg=DARK_BLUE
    ).grid(row=0, column=0, columnspan=2, pady=(5, 25))

    fields = [
        ("Account Number", "account"),
        ("Full Name", "name"),
        ("Password", "password"),
        ("Confirm Password", "confirm")
    ]

    global account_entry, name_entry, password_entry, confirm_entry

    account_entry = tk.Entry(
        card, font=("Arial", 12), width=27, relief="solid", bd=1
    )

    name_entry = tk.Entry(
        card, font=("Arial", 12), width=27, relief="solid", bd=1
    )

    password_entry = tk.Entry(
        card, font=("Arial", 12), width=27,
        show="*", relief="solid", bd=1
    )

    confirm_entry = tk.Entry(
        card, font=("Arial", 12), width=27,
        show="*", relief="solid", bd=1
    )

    entries = [
        account_entry,
        name_entry,
        password_entry,
        confirm_entry
    ]

    for i, (label, _) in enumerate(fields):
        tk.Label(
            card,
            text=label,
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=GRAY
        ).grid(
            row=i + 1,
            column=0,
            sticky="w",
            padx=10,
            pady=9
        )

        entries[i].grid(
            row=i + 1,
            column=1,
            padx=10,
            pady=9
        )

    tk.Button(
        card,
        text="CREATE ACCOUNT",
        font=("Arial", 11, "bold"),
        bg=BLUE,
        fg=WHITE,
        activebackground=NAVY,
        activeforeground=WHITE,
        width=25,
        height=2,
        relief="flat",
        cursor="hand2",
        command=create_account
    ).grid(
        row=5,
        column=0,
        columnspan=2,
        pady=(20, 10)
    )

    tk.Button(
        card,
        text="Already have an account? Login",
        font=("Arial", 10),
        bg=WHITE,
        fg=BLUE,
        relief="flat",
        cursor="hand2",
        command=show_login
    ).grid(
        row=6,
        column=0,
        columnspan=2
    )


def show_login():
    clear_window()

    header = tk.Frame(window, bg=NAVY)
    header.pack(fill="x")

    tk.Label(
        header,
        text="ONLINE BANKING",
        font=("Arial", 25, "bold"),
        bg=NAVY,
        fg=WHITE
    ).pack(pady=(18, 5))

    tk.Label(
        header,
        text="Secure • Simple • Reliable",
        font=("Arial", 10),
        bg=NAVY,
        fg="#BFD7EA"
    ).pack(pady=(0, 18))

    card = tk.Frame(
        window,
        bg=WHITE,
        highlightbackground="#D9E2EC",
        highlightthickness=1
    )
    card.pack(pady=50, padx=45, ipadx=35, ipady=25)

    tk.Label(
        card,
        text="Welcome Back",
        font=("Arial", 22, "bold"),
        bg=WHITE,
        fg=DARK_BLUE
    ).grid(
        row=0,
        column=0,
        columnspan=2,
        pady=(5, 5)
    )

    tk.Label(
        card,
        text="Login to your account",
        font=("Arial", 10),
        bg=WHITE,
        fg=GRAY
    ).grid(
        row=1,
        column=0,
        columnspan=2,
        pady=(0, 25)
    )

    tk.Label(
        card,
        text="Account Number",
        font=("Arial", 11, "bold"),
        bg=WHITE,
        fg=GRAY
    ).grid(
        row=2,
        column=0,
        sticky="w",
        padx=10,
        pady=10
    )

    global login_account, login_password

    login_account = tk.Entry(
        card,
        font=("Arial", 12),
        width=27,
        relief="solid",
        bd=1
    )
    login_account.grid(row=2, column=1, padx=10, pady=10)

    tk.Label(
        card,
        text="Password",
        font=("Arial", 11, "bold"),
        bg=WHITE,
        fg=GRAY
    ).grid(
        row=3,
        column=0,
        sticky="w",
        padx=10,
        pady=10
    )

    login_password = tk.Entry(
        card,
        font=("Arial", 12),
        width=27,
        show="*",
        relief="solid",
        bd=1
    )
    login_password.grid(row=3, column=1, padx=10, pady=10)

    tk.Button(
        card,
        text="LOGIN",
        font=("Arial", 11, "bold"),
        bg=BLUE,
        fg=WHITE,
        width=25,
        height=2,
        relief="flat",
        cursor="hand2",
        command=login
    ).grid(
        row=4,
        column=0,
        columnspan=2,
        pady=20
    )

    tk.Button(
        card,
        text="Create New Account",
        font=("Arial", 10),
        bg=WHITE,
        fg=BLUE,
        relief="flat",
        cursor="hand2",
        command=show_create_account
    ).grid(
        row=5,
        column=0,
        columnspan=2
    )


def show_dashboard(account, name):
    clear_window()

    header = tk.Frame(window, bg=NAVY)
    header.pack(fill="x")

    tk.Label(
        header,
        text="ONLINE BANKING",
        font=("Arial", 24, "bold"),
        bg=NAVY,
        fg=WHITE
    ).pack(pady=(15, 5))

    tk.Label(
        header,
        text="Customer Dashboard",
        font=("Arial", 10),
        bg=NAVY,
        fg="#BFD7EA"
    ).pack(pady=(0, 15))

    tk.Label(
        window,
        text=f"Welcome, {name}",
        font=("Arial", 22, "bold"),
        bg=BG,
        fg=DARK_BLUE
    ).pack(pady=(25, 5))

    tk.Label(
        window,
        text=f"Account Number: {account}",
        font=("Arial", 11),
        bg=BG,
        fg=GRAY
    ).pack()

    balance_card = tk.Frame(
        window,
        bg=LIGHT_BLUE,
        highlightbackground="#90CAF9",
        highlightthickness=1
    )
    balance_card.pack(
        pady=20,
        padx=60,
        fill="x"
    )

    tk.Label(
        balance_card,
        text="AVAILABLE BALANCE",
        font=("Arial", 10, "bold"),
        bg=LIGHT_BLUE,
        fg=GRAY
    ).pack(pady=(15, 5))

    balance_label = tk.Label(
        balance_card,
        text="₹0.00",
        font=("Arial", 28, "bold"),
        bg=LIGHT_BLUE,
        fg=NAVY
    )
    balance_label.pack(pady=(0, 15))

    tk.Label(
        window,
        text="Enter Amount",
        font=("Arial", 11, "bold"),
        bg=BG,
        fg=GRAY
    ).pack()

    amount_entry = tk.Entry(
        window,
        font=("Arial", 13),
        width=25,
        justify="center",
        relief="solid",
        bd=1
    )
    amount_entry.pack(pady=8)

    def refresh_balance():
        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT balance FROM accounts WHERE account_number = ?",
            (account,)
        )

        result = cursor.fetchone()
        connection.close()

        if result:
            balance_label.config(
                text=f"₹{result[0]:,.2f}"
            )

    def deposit():
        try:
            amount = float(amount_entry.get().strip())

            if amount <= 0:
                messagebox.showerror(
                    "Invalid Amount",
                    "Amount must be greater than zero."
                )
                return

            connection = connect_db()
            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE accounts
                SET balance = balance + ?
                WHERE account_number = ?
                """,
                (amount, account)
            )

            cursor.execute(
                "SELECT balance FROM accounts WHERE account_number = ?",
                (account,)
            )

            new_balance = cursor.fetchone()[0]

            cursor.execute(
                """
                INSERT INTO transactions
                (account_number, transaction_type, amount, balance)
                VALUES (?, ?, ?, ?)
                """,
                (account, "Deposit", amount, new_balance)
            )

            connection.commit()
            connection.close()

            amount_entry.delete(0, tk.END)
            refresh_balance()

            messagebox.showinfo(
                "Deposit Successful",
                f"₹{amount:,.2f} deposited successfully."
            )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid amount."
            )

    def withdraw():
        try:
            amount = float(amount_entry.get().strip())

            if amount <= 0:
                messagebox.showerror(
                    "Invalid Amount",
                    "Amount must be greater than zero."
                )
                return

            connection = connect_db()
            cursor = connection.cursor()

            cursor.execute(
                "SELECT balance FROM accounts WHERE account_number = ?",
                (account,)
            )

            current_balance = cursor.fetchone()[0]

            if amount > current_balance:
                connection.close()

                messagebox.showerror(
                    "Insufficient Funds",
                    f"Available balance: ₹{current_balance:,.2f}"
                )
                return

            new_balance = current_balance - amount

            cursor.execute(
                """
                UPDATE accounts
                SET balance = ?
                WHERE account_number = ?
                """,
                (new_balance, account)
            )

            cursor.execute(
                """
                INSERT INTO transactions
                (account_number, transaction_type, amount, balance)
                VALUES (?, ?, ?, ?)
                """,
                (account, "Withdraw", amount, new_balance)
            )

            connection.commit()
            connection.close()

            amount_entry.delete(0, tk.END)
            refresh_balance()

            messagebox.showinfo(
                "Withdrawal Successful",
                f"₹{amount:,.2f} withdrawn successfully."
            )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid amount."
            )

    def show_transactions():
        history = tk.Toplevel(window)
        history.title("Transaction History")
        history.geometry("760x500")
        history.configure(bg=BG)

        tk.Label(
            history,
            text="TRANSACTION HISTORY",
            font=("Arial", 20, "bold"),
            bg=NAVY,
            fg=WHITE
        ).pack(fill="x", ipady=15)

        frame = tk.Frame(history, bg=WHITE)
        frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=25
        )

        columns = (
            "type",
            "amount",
            "balance",
            "date"
        )

        tree = ttk.Treeview(
            frame,
            columns=columns,
            show="headings",
            height=15
        )

        tree.heading("type", text="Transaction")
        tree.heading("amount", text="Amount")
        tree.heading("balance", text="Balance")
        tree.heading("date", text="Date")

        tree.column("type", width=150)
        tree.column("amount", width=150)
        tree.column("balance", width=150)
        tree.column("date", width=220)

        tree.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT transaction_type,
                   amount,
                   balance,
                   transaction_date
            FROM transactions
            WHERE account_number = ?
            ORDER BY id DESC
            """,
            (account,)
        )

        records = cursor.fetchall()
        connection.close()

        for record in records:
            tree.insert(
                "",
                tk.END,
                values=(
                    record[0],
                    f"₹{record[1]:,.2f}",
                    f"₹{record[2]:,.2f}",
                    record[3]
                )
            )

        if not records:
            tk.Label(
                frame,
                text="No transactions available.",
                font=("Arial", 11),
                bg=WHITE,
                fg=GRAY
            ).pack(pady=10)

    buttons = tk.Frame(window, bg=BG)
    buttons.pack(pady=15)

    tk.Button(
        buttons,
        text="DEPOSIT",
        font=("Arial", 11, "bold"),
        bg=GREEN,
        fg=WHITE,
        width=15,
        height=2,
        relief="flat",
        cursor="hand2",
        command=deposit
    ).grid(row=0, column=0, padx=8)

    tk.Button(
        buttons,
        text="WITHDRAW",
        font=("Arial", 11, "bold"),
        bg=RED,
        fg=WHITE,
        width=15,
        height=2,
        relief="flat",
        cursor="hand2",
        command=withdraw
    ).grid(row=0, column=1, padx=8)

    tk.Button(
        window,
        text="VIEW TRANSACTION HISTORY",
        font=("Arial", 11, "bold"),
        bg=BLUE,
        fg=WHITE,
        width=32,
        height=2,
        relief="flat",
        cursor="hand2",
        command=show_transactions
    ).pack(pady=8)

    tk.Button(
        window,
        text="LOGOUT",
        font=("Arial", 10, "bold"),
        bg=NAVY,
        fg=WHITE,
        width=20,
        height=2,
        relief="flat",
        cursor="hand2",
        command=show_login
    ).pack(pady=10)

    refresh_balance()


window = tk.Tk()
window.title("Online Banking System")
window.geometry("700x720")
window.configure(bg=BG)
window.resizable(False, False)

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    rowheight=30,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 10, "bold")
)

show_create_account()

window.mainloop()