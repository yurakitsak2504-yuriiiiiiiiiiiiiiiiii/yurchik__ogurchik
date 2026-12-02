from customtkinter import *
from socket import *
import threading
from PIL import Image
set_appearance_mode("dark")
set_default_color_theme("green")
set_widget_scaling(1.099)


class MainWindow(CTk):
    def __init__(self):
        super().__init__()
        self.geometry('400x300')
        self.minsize(300, 200)

        self.label = None
        self.entry = None
        self.nickname = "yuriiiiiiiiiiiiiii"
        self.sock =  None
        self.is_show_menu = False
        self.title("yuriiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii's chat")
        self.attributes("-alpha", 0.9)
        self.iconbitmap("paiton.jfif (1).ico")
        self.menu_width = 30        
        self.menu_min = 30
        self.configure(fg_color="#2D6B10")
        self.menu_max = 200
        self.speed_animate_menu = 5
        self.anim_id = None

        self.menu_frame = CTkFrame(self, width=self.menu_width, corner_radius=0)
        self.menu_frame.pack(side='left', fill='y')
        self.menu_frame.pack_propagate(False)

        self.btn = CTkButton(self.menu_frame, text='▶', width=30,
                             command=self.toggle_show_menu)
        self.btn.pack(anchor='nw')

        self.main_area = CTkFrame(self, fg_color='transparent')
        self.main_area.pack(side='right', fill='both', expand=True)

        self.bottom_bar = CTkFrame(self.main_area, fg_color='transparent')
        self.bottom_bar.pack(side='bottom', fill='x', padx=5, pady=5)

        # прибрала () після send_messeage
        self.send_button = CTkButton(self.bottom_bar, text='>', width=50, height=40, command=self.send_messeage)
        self.send_button.pack(side='right', padx=(5, 0))

        self.message_entry = CTkEntry(self.bottom_bar,
                                      placeholder_text='Введіть повідомлення:',
                                      height=40,font=CTkFont(size=12, weight="bold")

)
        self.message_entry.pack(side='left', fill='x', expand=True)
        # додала enter
        #self.message_entry.bind('', lambda event: self.send_messeage())

        self.chat_field = CTkScrollableFrame(self.main_area)
        self.chat_field.pack(side='top', fill='both', expand=True, padx=5, pady=(5, 0))

        # додала виклик підключення
        self.connect_to_server()

    def toggle_show_menu(self):
        if self.is_show_menu:
            self.is_show_menu = False
            self.btn.configure(text='▶')
            if self.label:
                self.label.destroy()
                self.label = None
            if self.entry:
                self.entry.destroy()
                self.entry = None
        else:
            self.is_show_menu = True
            self.btn.configure(text='◀')
            self.label = CTkLabel(self.menu_frame, text='Імʼя')
            self.label.pack(pady=(30, 5))
            self.entry = CTkEntry(self.menu_frame)
            self.entry.pack(padx=5)

        if self.anim_id:
            self.after_cancel(self.anim_id)
        self.show_menu()

    def show_menu(self):
        target = self.menu_max if self.is_show_menu else self.menu_min

        if self.menu_width < target:
            self.menu_width = min(self.menu_width + self.speed_animate_menu, target)
        elif self.menu_width > target:
            self.menu_width = max(self.menu_width - self.speed_animate_menu, target)

        self.menu_frame.configure(width=self.menu_width)

        if self.menu_width != target:
            self.anim_id = self.after(10, self.show_menu)
        else:
            self.anim_id = None

    # додала :
    def add_messeage(self,messeage,img=None):
        messeage_frame = CTkFrame(self.chat_field, fg_color="black")
        messeage_frame.pack(pady=5,anchor="w")
        wraplenght_size = max(self.winfo_width()-self.menu_width-60,100)
        if img:
            pass
        else:
            # wraplength=, padx=10, pady=5
            CTkLabel(messeage_frame,text=messeage,text_color="white",wraplength=wraplenght_size,justify="left").pack(padx=10,pady=5)

    # вирівняла відступи
    def connect_to_server(self):
        try:
            self.sock = socket(AF_INET,SOCK_STREAM)
            self.sock.connect(('localhost', 8080))
            self.sock.send(self.nickname.encode())
            # start()
            threading.Thread(target=self.recv_messeage, daemon=True).start()
        except:
            self.sock = None
            self.add_messeage('Неіснує підключення до сервера')

    def recv_messeage(self):
        buffer = ""
        while True:
            try:
                chunk = self.sock.recv(4096)
                if not chunk:
                    break
                # перенесла з-під break
                buffer += chunk.decode()
                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    self.handle_line(line.strip())
            except:
                break
        self.sock.close()

    # дописала handle_line
    def handle_line(self, line):
        if not line:
            return
        parts = line.split("@", 2)
        if parts[0] == "TEXT" and len(parts) == 3:
            self.add_messeage(f"{parts[1]}: {parts[2]}")

    def send_messeage(self):
        # message_entry
        messeage = self.message_entry.get()
        # not messeage
        if not messeage:
            return
        if not self.sock:
            self.add_messeage('Нема підключення до сервака')
            return
        try:
            # \n, формат TEXT@
            data = f"TEXT@{self.nickname}@{messeage}\n"
            # data
            self.sock.sendall(data.encode())
            self.add_messeage(f"{self.nickname}:{messeage}")
            self.message_entry.delete(0,END)
        except:
            self.add_messeage('Не вдалось надіслати повідомлення')



win = MainWindow()
win.mainloop()