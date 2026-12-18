
import tkinter as tk
import sqlite3

from tkinter import ttk, messagebox
from cryptography.fernet import InvalidToken

from auth import AuthManager
from vault import VaultManager
from database import initialize_database


class SecureVaultApp:

    # ==========================================
    # APPLICATION INITIALISATION
    # ==========================================

    def __init__(self, root):

        self.root = root

        self.auth = AuthManager()
        self.vault = VaultManager(self.auth)

        self.root.title("SecureVault - Password Manager")
        self.root.geometry("1000x650")
        self.root.minsize(850, 550)
        self.root.configure(bg="#F1F5F9")

        # Application colours
        self.primary = "#2563EB"
        self.dark = "#16334E"
        self.background = "#F1F5F9"
        self.white = "#FFFFFF"
        self.text = "#1E293B"
        self.danger = "#DC2626"
        self.success = "#16A34A"

        self.configure_styles()

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.handle_close
        )

        self.show_login()

    # ==========================================
    # APPLICATION STYLES
    # ==========================================

    def configure_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            font=("Segoe UI", 10),
            rowheight=32,
            background=self.white,
            fieldbackground=self.white,
            foreground=self.text
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 11, "bold"),
            background=self.dark,
            foreground=self.white
        )

        style.map(
            "Treeview",
            background=[("selected", self.primary)],
            foreground=[("selected", self.white)]
        )

    # ==========================================
    # COMMON GUI COMPONENTS
    # ==========================================

    def clear_screen(self):

        for widget in self.root.winfo_children():
            widget.destroy()

    def create_button(
        self, parent, text, command,
        colour=None, width=18
    ):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=colour or self.primary,
            fg=self.white,
            activebackground=self.dark,
            activeforeground=self.white,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            width=width,
            pady=7
        )

    def create_input(self, parent, label, hidden=False):

        tk.Label(
            parent,
            text=label,
            bg=self.white,
            fg=self.text,
            font=("Segoe UI", 11)
        ).pack(anchor="w", pady=(8, 4))

        entry = tk.Entry(
            parent,
            font=("Segoe UI", 11),
            relief="solid",
            bd=1,
            show="*" if hidden else ""
        )

        entry.pack(fill="x", ipady=6)

        return entry

    def toggle_password(self, entry, variable):

        entry.configure(
            show="" if variable.get() else "*"
        )

    def show_operation_error(self, error, parent=None):

        parent = parent or self.root

        if isinstance(error, InvalidToken):

            message = (
                "Unable to decrypt the credential. "
                "The stored data may be damaged."
            )

        elif isinstance(error, sqlite3.Error):

            message = "A database operation failed."

        elif isinstance(error, NotImplementedError):

            message = "The requested service is incomplete."

        else:

            message = str(error)

        messagebox.showerror(
            "SecureVault Error",
            message,
            parent=parent
        )

    # ==========================================
    # LOGIN SCREEN
    # ==========================================

    def show_login(self):

        self.auth.logout()
        self.clear_screen()

        header = tk.Frame(
            self.root,
            bg=self.dark
        )

        header.pack(fill="x")

        tk.Label(
            header,
            text="SecureVault",
            font=("Segoe UI", 28, "bold"),
            bg=self.dark,
            fg=self.white
        ).pack(pady=(15, 4))

        tk.Label(
            header,
            text="Desktop Password Manager",
            font=("Segoe UI", 12),
            bg=self.dark,
            fg=self.white
        ).pack(pady=(0, 15))

        body = tk.Frame(
            self.root,
            bg=self.background
        )

        body.pack(fill="both", expand=True)

        card = tk.Frame(
            body,
            bg=self.white,
            padx=35,
            pady=20
        )

        card.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        tk.Label(
            card,
            text="Welcome Back",
            font=("Segoe UI", 22, "bold"),
            bg=self.white,
            fg=self.text
        ).pack(pady=8)

        self.login_username = self.create_input(
            card,
            "Username"
        )

        self.login_password = self.create_input(
            card,
            "Master Password",
            hidden=True
        )

        self.show_login_password = tk.BooleanVar(
            value=False
        )

        tk.Checkbutton(
            card,
            text="Show Password",
            variable=self.show_login_password,
            command=lambda: self.toggle_password(
                self.login_password,
                self.show_login_password
            ),
            bg=self.white,
            fg=self.text
        ).pack(anchor="w", pady=5)

        self.create_button(
            card,
            "Login",
            self.handle_login,
            width=30
        ).pack(pady=12)

        tk.Button(
            card,
            text="Create New Account",
            command=self.show_register,
            bg=self.white,
            fg=self.primary,
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 11)
        ).pack()

        self.login_username.focus_set()

        self.login_password.bind(
            "<Return>",
            lambda event: self.handle_login()
        )



    def show_register(self):

        self.auth.logout()
        self.clear_screen()

        card = tk.Frame(
            self.root,
            bg=self.white,
            padx=35,
            pady=20
        )

        card.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        tk.Label(
            card,
            text="Create Account",
            font=("Segoe UI", 24, "bold"),
            bg=self.white,
            fg=self.dark
        ).pack(pady=8)

        self.register_username = self.create_input(
            card,
            "Username"
        )

        self.register_password = self.create_input(
            card,
            "Master Password",
            hidden=True
        )

        self.confirm_password = self.create_input(
            card,
            "Confirm Master Password",
            hidden=True
        )

        tk.Label(
            card,
            text="Use at least 15 characters.",
            font=("Segoe UI", 9),
            bg=self.white,
            fg="#64748B"
        ).pack(anchor="w", pady=5)

        self.create_button(
            card,
            "Register",
            self.handle_register,
            width=30
        ).pack(pady=12)

        tk.Button(
            card,
            text="Back to Login",
            command=self.show_login,
            bg=self.white,
            fg=self.primary,
            relief="flat",
            cursor="hand2"
        ).pack()

        self.register_username.focus_set()

        self.confirm_password.bind(
            "<Return>",
            lambda event: self.handle_register()
        )

  

    def show_dashboard(self):

        if not self.auth.is_logged_in():

            self.show_login()
            return

        self.clear_screen()

        # Header
        header = tk.Frame(
            self.root,
            bg=self.dark
        )

        header.pack(fill="x")

        tk.Label(
            header,
            text="SecureVault",
            font=("Segoe UI", 22, "bold"),
            bg=self.dark,
            fg=self.white
        ).pack(
            side="left",
            padx=20,
            pady=12
        )

        self.create_button(
            header,
            "Logout",
            self.handle_logout,
            colour=self.danger,
            width=10
        ).pack(
            side="right",
            padx=20,
            pady=8
        )

        tk.Label(
            header,
            text=(
                "Welcome, "
                + self.auth.get_current_username()
            ),
            font=("Segoe UI", 11),
            bg=self.dark,
            fg=self.white
        ).pack(
            side="right",
            padx=10
        )

        # Main dashboard content
        content = tk.Frame(
            self.root,
            bg=self.background,
            padx=20,
            pady=12
        )

        content.pack(
            fill="both",
            expand=True
        )

        # Fixed grid layout
        content.columnconfigure(0, weight=1)
        content.rowconfigure(3, weight=1)

        # Dashboard title
        tk.Label(
            content,
            text="My Passwords",
            font=("Segoe UI", 22, "bold"),
            bg=self.background,
            fg=self.text
        ).grid(
            row=0,
            column=0,
            sticky="w",
            pady=(0, 8)
        )

        # Credential count and vault status
        status_frame = tk.Frame(
            content,
            bg=self.white,
            padx=12,
            pady=10
        )

        status_frame.grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(0, 8)
        )

        self.count_var = tk.StringVar(
            value="Saved credentials: 0"
        )

        tk.Label(
            status_frame,
            textvariable=self.count_var,
            font=("Segoe UI", 11, "bold"),
            bg=self.white,
            fg=self.dark
        ).pack(side="left")

        tk.Label(
            status_frame,
            text="Vault Status: Unlocked",
            font=("Segoe UI", 11, "bold"),
            bg=self.white,
            fg=self.success
        ).pack(side="right")

        # Search toolbar
        toolbar = tk.Frame(
            content,
            bg=self.background
        )

        toolbar.grid(
            row=2,
            column=0,
            sticky="ew",
            pady=(0, 10)
        )

        self.search_var = tk.StringVar()

        search_entry = tk.Entry(
            toolbar,
            textvariable=self.search_var,
            font=("Segoe UI", 11)
        )

        search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=7,
            padx=(0, 8)
        )

        search_entry.bind(
            "<Return>",
            lambda event: self.handle_search()
        )

        self.create_button(
            toolbar,
            "Search",
            self.handle_search,
            width=10
        ).pack(side="left", padx=4)

        self.create_button(
            toolbar,
            "Clear",
            self.clear_search,
            width=8
        ).pack(side="left", padx=4)

        self.create_button(
            toolbar,
            "+ Add New",
            self.show_credential_form,
            width=12
        ).pack(side="right")

       

        table_frame = tk.Frame(content)

        table_frame.grid(
            row=3,
            column=0,
            sticky="nsew"
        )

        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)

        columns = (
            "id",
            "website",
            "username",
            "password"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
            height=6
        )

        self.tree.heading("id", text="ID")
        self.tree.heading("website", text="Website")
        self.tree.heading("username", text="Username")
        self.tree.heading("password", text="Password")

        self.tree.column(
            "id",
            width=50,
            minwidth=40,
            stretch=False,
            anchor="center"
        )

        self.tree.column(
            "website",
            width=220,
            minwidth=100
        )

        self.tree.column(
            "username",
            width=250,
            minwidth=120
        )

        self.tree.column(
            "password",
            width=150,
            minwidth=100,
            anchor="center"
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        scrollbar.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        self.tree.bind(
            "<Double-1>",
            lambda event: self.handle_view()
        )

       

        actions = tk.Frame(
            content,
            bg=self.background
        )

        actions.grid(
            row=4,
            column=0,
            sticky="ew",
            pady=(10, 5)
        )

        for column in range(4):

            actions.columnconfigure(
                column,
                weight=1
            )

        self.create_button(
            actions,
            "View Password",
            self.handle_view,
            width=16
        ).grid(
            row=0,
            column=0,
            sticky="ew",
            padx=4
        )

        self.create_button(
            actions,
            "Edit",
            self.handle_edit,
            width=12
        ).grid(
            row=0,
            column=1,
            sticky="ew",
            padx=4
        )

        self.create_button(
            actions,
            "Delete",
            self.handle_delete,
            colour=self.danger,
            width=12
        ).grid(
            row=0,
            column=2,
            sticky="ew",
            padx=4
        )

        self.create_button(
            actions,
            "Refresh",
            self.refresh_dashboard,
            width=12
        ).grid(
            row=0,
            column=3,
            sticky="ew",
            padx=4
        )

        # Footer
        tk.Label(
            content,
            text="SecureVault | Encrypted Local Storage",
            font=("Segoe UI", 9),
            bg=self.background,
            fg="#64748B"
        ).grid(
            row=5,
            column=0,
            pady=(3, 0)
        )

        self.refresh_dashboard()



    def show_credential_form(self, credential=None):

        if not self.auth.is_logged_in():

            self.show_login()
            return

        is_edit = credential is not None

        form = tk.Toplevel(self.root)

        form.title(
            "Edit Credential"
            if is_edit
            else "Add New Credential"
        )

        form.geometry("500x600")
        form.minsize(450, 550)
        form.resizable(True, True)
        form.configure(bg=self.white)
        form.transient(self.root)
        form.grab_set()

        container = tk.Frame(
            form,
            bg=self.white,
            padx=25,
            pady=12
        )

        container.pack(
            fill="both",
            expand=True
        )

        tk.Label(
            container,
            text=(
                "Edit Credential"
                if is_edit
                else "Add New Credential"
            ),
            font=("Segoe UI", 20, "bold"),
            bg=self.white,
            fg=self.dark
        ).pack(pady=8)

        website = self.create_input(
            container,
            "Website / Application"
        )

        username = self.create_input(
            container,
            "Username / Email"
        )

        password = self.create_input(
            container,
            "Password",
            hidden=True
        )

        notes = self.create_input(
            container,
            "Notes (Optional)"
        )

        show_password = tk.BooleanVar(value=False)

        tk.Checkbutton(
            container,
            text="Show Password",
            variable=show_password,
            command=lambda: self.toggle_password(
                password,
                show_password
            ),
            bg=self.white,
            fg=self.text
        ).pack(anchor="w", pady=4)

        # Populate existing information when editing
        if is_edit:

            website.insert(
                0,
                credential["website"]
            )

            username.insert(
                0,
                credential["username"]
            )

            password.insert(
                0,
                credential["password"]
            )

            notes.insert(
                0,
                credential.get("notes", "")
            )

        credential_id = (
            credential["credential_id"]
            if is_edit
            else None
        )

        self.create_button(
            container,
            "Generate Password",
            lambda: self.handle_generate(password),
            width=25
        ).pack(pady=7)

        # Save and Cancel buttons
        buttons = tk.Frame(
            container,
            bg=self.white
        )

        buttons.pack(
            fill="x",
            pady=8
        )

        self.create_button(
            buttons,
            "Update Credential"
            if is_edit
            else "Save Credential",
            lambda: self.handle_save(
                website.get(),
                username.get(),
                password.get(),
                notes.get(),
                form,
                credential_id
            ),
            colour=self.success,
            width=18
        ).pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 5)
        )

        self.create_button(
            buttons,
            "Cancel",
            form.destroy,
            colour="#64748B",
            width=12
        ).pack(
            side="right",
            fill="x",
            expand=True,
            padx=(5, 0)
        )

        website.focus_set()

   

    def handle_register(self):

        username = self.register_username.get().strip()
        password = self.register_password.get()
        confirmation = self.confirm_password.get()

        if not username or not password or not confirmation:

            messagebox.showerror(
                "Registration Error",
                "Please complete all required fields."
            )

            return

        if len(password) < 15:

            messagebox.showerror(
                "Registration Error",
                "Use at least 15 characters."
            )

            return

        if password != confirmation:

            messagebox.showerror(
                "Registration Error",
                "Passwords do not match."
            )

            return

        try:

            result = self.auth.register(
                username,
                password,
                confirmation
            )

            if result is False:

                raise ValueError(
                    "Registration unsuccessful."
                )

        except (
            ValueError,
            sqlite3.Error,
            NotImplementedError
        ) as error:

            self.show_operation_error(error)
            return

        messagebox.showinfo(
            "Registration Successful",
            "Account created successfully. "
            "You can now log in."
        )

        self.show_login()

  

    def handle_login(self):

        username = self.login_username.get().strip()
        password = self.login_password.get()

        if not username or not password:

            messagebox.showerror(
                "Login Error",
                "Please complete all fields."
            )

            return

        try:

            self.auth.login(
                username,
                password
            )

            if not self.auth.is_logged_in():

                raise ValueError(
                    "Invalid username or master password."
                )

        except (
            ValueError,
            sqlite3.Error,
            NotImplementedError
        ) as error:

            self.auth.logout()

            self.login_password.delete(
                0,
                tk.END
            )

            self.show_operation_error(error)

            return

        self.show_dashboard()

  

    def handle_logout(self):

        confirm = messagebox.askyesno(
            "Logout",
            "Are you sure you want to log out?"
        )

        if confirm:

            self.auth.logout()
            self.show_login()

  

    def handle_save(
        self,
        website,
        username,
        password,
        notes,
        form,
        credential_id=None
    ):

        try:

            if credential_id is None:

                self.vault.add_password(
                    website,
                    username,
                    password,
                    notes
                )

                success_message = (
                    "Credential saved successfully."
                )

            else:

                self.vault.update_password(
                    credential_id,
                    website,
                    username,
                    password,
                    notes
                )

                success_message = (
                    "Credential updated successfully."
                )

        except (
            ValueError,
            PermissionError,
            sqlite3.Error,
            InvalidToken,
            NotImplementedError
        ) as error:

            self.show_operation_error(
                error,
                parent=form
            )

            return

        form.destroy()

        self.refresh_dashboard()

        messagebox.showinfo(
            "Success",
            success_message
        )



    def get_selected_id(self):

        selection = self.tree.selection()

        if not selection:

            messagebox.showwarning(
                "Selection Required",
                "Please select a credential first."
            )

            return None

        values = self.tree.item(
            selection[0],
            "values"
        )

        return int(values[0])

   

    def populate_table(self, credentials):

        for item in self.tree.get_children():

            self.tree.delete(item)

        for credential in credentials:

            self.tree.insert(
                "",
                "end",
                values=(
                    credential["credential_id"],
                    credential["website"],
                    credential["username"],
                    "********"
                )
            )

    

    def refresh_dashboard(self):

        if not self.auth.is_logged_in():

            self.show_login()
            return

        try:

            credentials = self.vault.get_passwords()

            self.populate_table(credentials)

            self.count_var.set(
                f"Saved credentials: {len(credentials)}"
            )

            self.search_var.set("")

        except (
            ValueError,
            PermissionError,
            sqlite3.Error,
            InvalidToken,
            NotImplementedError
        ) as error:

            self.populate_table([])

            self.count_var.set(
                "Saved credentials: unavailable"
            )

            self.show_operation_error(error)



    def handle_search(self):

        keyword = self.search_var.get().strip()

        try:

            results = self.vault.search_passwords(
                keyword
            )

            self.populate_table(results)

            if not results:

                messagebox.showinfo(
                    "Search Results",
                    "No matching credentials found."
                )

        except (
            ValueError,
            PermissionError,
            sqlite3.Error,
            InvalidToken,
            NotImplementedError
        ) as error:

            self.show_operation_error(error)

    def clear_search(self):

        self.search_var.set("")

        self.refresh_dashboard()

  

    def handle_view(self):

        credential_id = self.get_selected_id()

        if credential_id is None:

            return

        try:

            credential = self.vault.get_password(
                credential_id
            )

        except (
            ValueError,
            PermissionError,
            sqlite3.Error,
            InvalidToken,
            NotImplementedError
        ) as error:

            self.show_operation_error(error)
            return

        window = tk.Toplevel(self.root)

        window.title("View Credential")
        window.geometry("500x500")
        window.minsize(450, 460)
        window.resizable(True, True)
        window.configure(bg=self.white)
        window.transient(self.root)
        window.grab_set()

        content = tk.Frame(
            window,
            bg=self.white,
            padx=25,
            pady=15
        )

        content.pack(
            fill="both",
            expand=True
        )

        tk.Label(
            content,
            text="Credential Details",
            font=("Segoe UI", 20, "bold"),
            bg=self.white,
            fg=self.dark
        ).pack(pady=8)

        website_entry = self.create_input(
            content,
            "Website"
        )

        website_entry.insert(
            0,
            credential["website"]
        )

        website_entry.configure(
            state="readonly"
        )

        username_entry = self.create_input(
            content,
            "Username"
        )

        username_entry.insert(
            0,
            credential["username"]
        )

        username_entry.configure(
            state="readonly"
        )

        password_entry = self.create_input(
            content,
            "Password",
            hidden=True
        )

        password_entry.insert(
            0,
            credential["password"]
        )

        password_entry.configure(
            state="readonly"
        )

        show_password = tk.BooleanVar(value=False)

        tk.Checkbutton(
            content,
            text="Show Password",
            variable=show_password,
            command=lambda: self.toggle_password(
                password_entry,
                show_password
            ),
            bg=self.white,
            fg=self.text
        ).pack(anchor="w", pady=4)

        notes_entry = self.create_input(
            content,
            "Notes"
        )

        notes_entry.insert(
            0,
            credential.get("notes", "")
        )

        notes_entry.configure(
            state="readonly"
        )

        self.create_button(
            content,
            "Close",
            window.destroy,
            width=20
        ).pack(pady=10)

    

    def handle_edit(self):

        credential_id = self.get_selected_id()

        if credential_id is None:

            return

        try:

            credential = self.vault.get_password(
                credential_id
            )

            self.show_credential_form(
                credential
            )

        except (
            ValueError,
            PermissionError,
            sqlite3.Error,
            InvalidToken,
            NotImplementedError
        ) as error:

            self.show_operation_error(error)

 

    def handle_delete(self):

        credential_id = self.get_selected_id()

        if credential_id is None:

            return

        confirm = messagebox.askyesno(
            "Confirm Deletion",
            "Are you sure you want to delete "
            "this credential?"
        )

        if not confirm:

            return

        try:

            self.vault.delete_password(
                credential_id
            )

            self.refresh_dashboard()

            messagebox.showinfo(
                "Success",
                "Credential deleted successfully."
            )

        except (
            ValueError,
            PermissionError,
            sqlite3.Error,
            InvalidToken,
            NotImplementedError
        ) as error:

            self.show_operation_error(error)

  

    def handle_generate(self, password_entry):

        try:

            self.vault.require_login()

            password = self.vault.generate_password(16)

            password_entry.delete(
                0,
                tk.END
            )

            password_entry.insert(
                0,
                password
            )

        except (
            ValueError,
            PermissionError
        ) as error:

            self.show_operation_error(error)

   

    def handle_close(self):

        self.auth.logout()

        self.clear_screen()

        self.root.destroy()




if __name__ == "__main__":

    initialize_database()

    root = tk.Tk()

    app = SecureVaultApp(root)

    root.mainloop()
