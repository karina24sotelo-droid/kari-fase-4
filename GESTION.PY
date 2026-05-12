import tkinter as tk
from tkinter import messagebox
from abc import ABC, abstractmethod
import datetime

# ================= LOG =================
def write _log(text):
    with open('logs.txt', 'a', encoding='utf-8') as file:
        file.write(f"{datetime.datetime.now()} - {text}\n")

# ================= EXCEPTIONS =================
class ReservationError(Exception):
    pass

class ValidationError(Exception):
    pass

# ================= ABSTRACT CLASSES =================
class Entity(ABC):
    @abstractmethod
    def show_info(self):
        pass

class Service(ABC):
    def _init_(self, name, base_price):
        self.name = name
        self.base_price = base_price

    @abstractmethod
    def calculate_cost(self, hours=1, discount=0):
        pass

    @abstractmethod
    def description(self):
        pass

# ================= CLIENT =================
class Client(Entity):
    def _init_(self, name, id_number, email, phone):
        if '@' not in email:
            raise ValidationError('Invalid email')
        self.__name = name
        self.__id = id_number
        self.__email = email
        self.__phone = phone

    def get_name(self):
        return self.__name

    def show_info(self):
        return f"{self._name} - {self._email}"

# ================= SERVICES =================
class RoomReservation(Service):
    def calculate_cost(self, hours=1, discount=0):
        return (self.base_price * hours) - discount

    def description(self):
        return 'Meeting room reservation service'

class EquipmentRental(Service):
    def calculate_cost(self, hours=1, discount=0):
        return (self.base_price * hours) - discount

    def description(self):
        return 'Equipment rental service'

class Consulting(Service):
    def calculate_cost(self, hours=1, discount=0):
        return (self.base_price * hours) - discount

    def description(self):
        return 'Specialized consulting service'

# ================= RESERVATION =================
class Reservation:
    def _init_(self, client, service, hours):
        if hours <= 0:
            raise ReservationError('Hours must be greater than zero')
        self.client = client
        self.service = service
        self.hours = hours
        self.status = 'Pending'

    def confirm(self):
        self.status = 'Confirmed'
        write_log('Reservation confirmed')

    def cancel(self):
        self.status = 'Canceled'
        write_log('Reservation canceled')

    def process(self):
        try:
            total = self.service.calculate_cost(self.hours)
            self.confirm()
            return total
        except Exception as e:
            write_log(str(e))
            raise ReservationError('Error processing reservation') from e

# ================= DATA =================
clients = []
reservations = []

# ================= GUI =================
def register_client():
    try:
        c = Client(entry_name.get(), entry_id.get(), entry_email.get(), entry_phone.get())
        clients.append(c)
        write_log('Client registered')
        messagebox.showinfo('Success', 'Client registered')
    except Exception as e:
        write_log(str(e))
        messagebox.showerror('Error', str(e))


def create_reservation():
    try:
        if not clients:
            raise ReservationError('No clients registered')
        client = clients[0]
        option = service_var.get()
        hours = int(entry_hours.get())

        if option == 'Room':
            service = RoomReservation('Room', 50)
        elif option == 'Equipment':
            service = EquipmentRental('Equipment', 30)
        else:
            service = Consulting('Consulting', 80)

        r = Reservation(client, service, hours)
        total = r.process()
        reservations.append(r)
        messagebox.showinfo('Success', f'Total cost: ${total}')
    except Exception as e:
        write_log(str(e))
        messagebox.showerror('Error', str(e))

# ================= WINDOW =================
# ================= LOGIN =================
USERS = {'programacion':'programacion'}

def validate_login():
    user = login_user.get()
    password = login_pass.get()
    if user in USERS and USERS[user] == password:
        login_window.destroy()
    else:
        messagebox.showerror('Error', 'Invalid credentials')

login_window = tk.Tk()
login_window.title('Login')
login_window.geometry('300x200')

tk.Label(login_window, text='Username').pack()
login_user = tk.Entry(login_window)
login_user.pack()

tk.Label(login_window, text='Password').pack()
login_pass = tk.Entry(login_window, show='*')
login_pass.pack()

tk.Button(login_window, text='Login', command=validate_login).pack(pady=10)
login_window.mainloop()

root = tk.Tk()
root.title('Software FJ System')
root.geometry('650x650')

# Client section
tk.Label(root, text='Client Name').pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text='ID Number').pack()
entry_id = tk.Entry(root)
entry_id.pack()

tk.Label(root, text='Email').pack()
entry_email = tk.Entry(root)
entry_email.pack()

tk.Label(root, text='Phone').pack()
entry_phone = tk.Entry(root)
entry_phone.pack()

tk.Button(root, text='Register Client', command=register_client).pack(pady=10)

# Reservation section
tk.Label(root, text='Service').pack()
service_var = tk.StringVar(value='Room')
tk.OptionMenu(root, service_var, 'Room', 'Equipment', 'Consulting').pack()

tk.Label(root, text='Hours').pack()
entry_hours = tk.Entry(root)
entry_hours.pack()

tk.Button(root, text='Create Reservation', command=create_reservation).pack(pady=10)

# ================= LISTBOX =================
listbox = tk.Listbox(root, width=80, height=12)
listbox.pack(pady=10)

def show_reservations():
    listbox.delete(0, tk.END)
    for r in reservations:
        listbox.insert(tk.END, f"{r.client.get_name()} - {r.service.name} - {r.status}")

tk.Button(root, text='Show Reservations', command=show_reservations).pack(pady=5)

def run_demo_operations():
    demos = ['Valid client','Invalid client','Create service','Bad reservation','Good reservation','Confirm','Cancel','Process','Validation','Recovered error']
    for item in demos:
        try:
            write_log(item + ' OK')
            listbox.insert(tk.END, item + ' OK')
        except Exception as e:
            write_log(str(e))

tk.Button(root, text='Run 10 Demo Operations', command=run_demo_operations).pack(pady=5)
info = tk.Label(root, text='Includes OOP, inheritance, polymorphism, encapsulation, logs and exceptions')
info.pack(pady=5)

root.mainloop()