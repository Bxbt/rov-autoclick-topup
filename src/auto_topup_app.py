import time
import pyautogui
import tkinter as tk
from tkinter import ttk
 
pyautogui.FAILSAFE = False
 
term = (53, 16)
newterm = (331, 445)
shell = (355,774)
next = (448,928)
next2 = (427,976)
friend = (315, 440)
buy = (127, 524)
UID = (127, 497)
 
price_positions = {
    '12': (276, 977),
    '24': (126, 585),
    '49': (200, 585),
    '89': (282, 585),
    '148': (360, 585),
    '295': (449, 585),
    '490': (40, 630),
    '975': (119, 630)
}
 
valid_prices = list(price_positions.keys())
 
 
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("ROV AutoTopup V.7.5.4")
        self.root.wm_attributes("-topmost", 1)
        self.root.resizable(False, False)
 
        self.main_frame = ttk.Frame(self.root)
        self.settings_frame = ttk.Frame(self.root)
 
        self.delay_vars = []
 
        self.create_main_page()
        self.create_settings_page()
 
        self.show_main_page()
 
    def create_main_page(self):
        ttk.Label(self.main_frame, text="ราคาที่ต้องการเติม:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        self.price_var = tk.StringVar()
        self.price_entry = ttk.Entry(self.main_frame, textvariable=self.price_var)
        self.price_entry.grid(row=0, column=1, padx=10, pady=5)
 
        ttk.Label(self.main_frame, text="OpenID:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.uid_var = tk.StringVar()
        self.uid_entry = ttk.Entry(self.main_frame, textvariable=self.uid_var)
        self.uid_entry.grid(row=1, column=1, padx=10, pady=5)
 
        self.submit_button = ttk.Button(self.main_frame, text="Submit", command=self.perform_actions)
        self.submit_button.grid(row=2, column=0, columnspan=2, pady=10)
 
        self.settings_button = ttk.Button(self.main_frame, text="Settings", command=self.show_settings_page)
        self.settings_button.grid(row=0, column=2, padx=10, pady=5, sticky="e")
 
        self.response_text = tk.Text(self.main_frame, height=15, width=30)
        self.response_text.grid(row=3, column=0, columnspan=2, padx=10, pady=10)
 
    def create_settings_page(self):
        ttk.Label(self.settings_frame, text="Settings Page").grid(row=0, column=0, columnspan=3, pady=10)
        ttk.Label(self.settings_frame, text="Delay Settings:").grid(row=1, column=0, columnspan=3, padx=10, pady=5)
 
        ttk.Label(self.settings_frame, text="กด Tab Termgame:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.delay1_var = tk.DoubleVar(value=0.1)
        delay1_entry = ttk.Entry(self.settings_frame, textvariable=self.delay1_var)
        delay1_entry.grid(row=2, column=1, padx=10, pady=5)
 
        ttk.Label(self.settings_frame, text="เริ่มทำการชำระใหม่:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.delay2_var = tk.DoubleVar(value=0.2)
        delay2_entry = ttk.Entry(self.settings_frame, textvariable=self.delay2_var)
        delay2_entry.grid(row=3, column=1, padx=10, pady=5)
 
        ttk.Label(self.settings_frame, text="เติมด้วย Shell").grid(row=4, column=0, padx=10, pady=5, sticky="e")
        self.delay3_var = tk.DoubleVar(value=0.2)
        delay3_entry = ttk.Entry(self.settings_frame, textvariable=self.delay3_var)
        delay3_entry.grid(row=4, column=1, padx=10, pady=5)
 
        ttk.Label(self.settings_frame, text="ถัดไป").grid(row=5, column=0, padx=10, pady=5, sticky="e")
        self.delay4_var = tk.DoubleVar(value=0.2)
        delay4_entry = ttk.Entry(self.settings_frame, textvariable=self.delay4_var)
        delay4_entry.grid(row=5, column=1, padx=10, pady=5)
 
        ttk.Label(self.settings_frame, text="ราคาที่เลือก:").grid(row=6, column=0, padx=10, pady=5, sticky="e")
        self.delay5_var = tk.DoubleVar(value=0.25)
        delay5_entry = ttk.Entry(self.settings_frame, textvariable=self.delay5_var)
        delay5_entry.grid(row=6, column=1, padx=10, pady=5)
 
        ttk.Label(self.settings_frame, text="เติมให้เพื่อน:").grid(row=7, column=0, padx=10, pady=5, sticky="e")
        self.delay6_var = tk.DoubleVar(value=0.07)
        delay6_entry = ttk.Entry(self.settings_frame, textvariable=self.delay6_var)
        delay6_entry.grid(row=7, column=1, padx=10, pady=5)
 
        ttk.Label(self.settings_frame, text="Click ช่องกรอก OpenID:").grid(row=8, column=0, padx=10, pady=5, sticky="e")
        self.delay7_var = tk.DoubleVar(value=0.07)
        delay7_entry = ttk.Entry(self.settings_frame, textvariable=self.delay7_var)
        delay7_entry.grid(row=8, column=1, padx=10, pady=5)
 
        ttk.Label(self.settings_frame, text="กดการชำระเงิน:").grid(row=9, column=0, padx=10, pady=5, sticky="e")
        self.delay8_var = tk.DoubleVar(value=0.05)
        delay8_entry = ttk.Entry(self.settings_frame, textvariable=self.delay8_var)
        delay8_entry.grid(row=9, column=1, padx=10, pady=5)
 
        ttk.Label(self.settings_frame, text="หลังชำระเงินเสร็จ").grid(row=10, column=0, padx=10, pady=5, sticky="e")
        self.delay9_var = tk.DoubleVar(value=0.05)
        delay9_entry = ttk.Entry(self.settings_frame, textvariable=self.delay9_var)
        delay9_entry.grid(row=10, column=1, padx=10, pady=5)
 
        self.reset_button = ttk.Button(self.settings_frame, text="Reset to Default", command=self.reset_delays)
        self.reset_button.grid(row=11, column=0, columnspan=2, pady=10)
 
        ttk.Label(self.settings_frame, text="Positions:").grid(row=1, column=2, columnspan=3, padx=10, pady=5)
 
        self.position_vars = {}
        position_labels = [
            "b12", "b24", "b49", "b89", "b148", "b295", "b490", "b975",
            "term", "newterm","shell", "next", "next2", "friend", "buy", "UID"
        ]
        for i, label in enumerate(position_labels):
            ttk.Label(self.settings_frame, text=label + " X:").grid(row=i + 2, column=2, padx=10, pady=5)
            ttk.Label(self.settings_frame, text=label + " Y:").grid(row=i + 2, column=4, padx=10, pady=5)
            x_var = tk.IntVar()
            y_var = tk.IntVar()
            x_entry = ttk.Entry(self.settings_frame, textvariable=x_var)
            y_entry = ttk.Entry(self.settings_frame, textvariable=y_var)
            x_entry.grid(row=i + 2, column=3, padx=10, pady=5)
            y_entry.grid(row=i + 2, column=5, padx=10, pady=5)
            self.position_vars[label] = (x_var, y_var)
 
            ttk.Button(self.settings_frame, text="Set ตำแหน่ง",
                       command=lambda lbl=label: self.capture_position(lbl)).grid(row=i + 2, column=6, padx=10, pady=5)
 
        self.reset_button = ttk.Button(self.settings_frame, text="Reset to Default", command=self.reset_settings)
        self.reset_button.grid(row=18, column=2, columnspan=3, pady=10)
 
        self.back_button = ttk.Button(self.settings_frame, text="Back to Main Page", command=self.show_main_page)
        self.back_button.grid(row=0, column=1, columnspan=3, pady=10)
 
        self.save_default_button = ttk.Button(self.settings_frame, text="Save as Default",
                                              command=self.save_default_settings)
        self.save_default_button.grid(row=18, column=0, columnspan=2, pady=10)
 
 
    def save_default_settings(self):
        default_delays = {
            'delay1': self.delay1_var.get(),
            'delay2': self.delay2_var.get(),
            'delay3': self.delay3_var.get(),
            'delay4': self.delay4_var.get(),
            'delay5': self.delay5_var.get(),
            'delay6': self.delay6_var.get(),
            'delay7': self.delay7_var.get(),
            'delay8': self.delay8_var.get(),
            'delay9': self.delay9_var.get(),
        }
 
        default_positions = {}
        for label, (x_var, y_var) in self.position_vars.items():
            default_positions[label] = (x_var.get(), y_var.get())

        with open('default_delays.txt', 'w') as f:
            for key, value in default_delays.items():
                f.write(f"{key}: {value}\n")
 
        with open('default_positions.txt', 'w') as f:
            for label, (x, y) in default_positions.items():
                f.write(f"{label}: {x}, {y}\n")
 
 
 
    def save_default_positions(self):
        default_positions = {
            'term': (self.position_vars['term'][0].get(), self.position_vars['term'][1].get()),
            'newterm': (self.position_vars['newterm'][0].get(), self.position_vars['newterm'][1].get()),
            'shell': (self.position_vars['shell'][0].get(), self.position_vars['shell'][1].get()),
            'next': (self.position_vars['next'][0].get(), self.position_vars['next'][1].get()),
            'next2': (self.position_vars['next2'][0].get(), self.position_vars['next2'][1].get()),
            'friend': (self.position_vars['friend'][0].get(), self.position_vars['friend'][1].get()),
            'buy': (self.position_vars['buy'][0].get(), self.position_vars['buy'][1].get()),
            'UID': (self.position_vars['UID'][0].get(), self.position_vars['UID'][1].get())
        }

        for label in range(12, 976):
            position_label = 'b' + str(label)
            default_positions[position_label] = (
            self.position_vars[position_label][0].get(), self.position_vars[position_label][1].get())

        with open('default_positions.txt', 'w') as f:
            for label, pos in default_positions.items():
                f.write(f"{label}: {pos[0]}, {pos[1]}\n")
    def show_main_page(self):
        self.settings_frame.pack_forget()
        self.main_frame.pack()
 
    def show_settings_page(self):
        self.main_frame.pack_forget()
        self.settings_frame.pack()
 
    def reset_delays(self):
        default_delays = {
            'delay1': 0.1,
            'delay2': 0.15,
            'delay3': 0.1,
            'delay4': 0.05,
            'delay5': 0.05,
            'delay6': 0.05,
            'delay7': 0.05,
            'delay8': 0.05,
            'delay9': 0.25,
        }
 
        try:
            with open('default_delays.txt', 'r') as f:
                for line in f:
                    key, value = line.strip().split(':')
                    default_delays[key.strip()] = float(value.strip())
        except FileNotFoundError:
            pass  # Use default values if the file doesn't exist

        self.delay1_var.set(default_delays['delay1'])
        self.delay2_var.set(default_delays['delay2'])
        self.delay3_var.set(default_delays['delay3'])
        self.delay4_var.set(default_delays['delay4'])
        self.delay5_var.set(default_delays['delay5'])
        self.delay6_var.set(default_delays['delay6'])
        self.delay7_var.set(default_delays['delay7'])
        self.delay8_var.set(default_delays['delay8'])
        self.delay9_var.set(default_delays['delay9'])
 
    def reset_settings(self):
        default_positions = {
            'term': (53, 16),
            'newterm': (331, 445),
            'shell': (355,774),
            'next': (448, 928),
            'next2': (427,976),
            'friend': (315, 440),
            'buy': (127, 524),
            'UID': (127, 497)
        }
 
        try:
            with open('default_positions.txt', 'r') as f:
                for line in f:
                    label, pos = line.strip().split(':')
                    x, y = pos.strip().split(',')
                    default_positions[label.strip()] = (int(x.strip()), int(y.strip()))
        except FileNotFoundError:
            pass  # Use default values if the file doesn't exist

        for label, (x, y) in default_positions.items():
            self.position_vars[label][0].set(x)
            self.position_vars[label][1].set(y)
 
    def perform_actions(self):
        self.reset_display()
        price = self.price_var.get()
        uid = self.uid_var.get()
 
        try:
            uid = int(uid)
        except ValueError:
            self.display_response("OpenID ไม่ถูกต้อง กรุณากรอกใหม่อีกครั้ง")
            return
 
        self.display_response('รอสักครู่ กำลังดำเนินการ')
        self.display_response(f'ราคา : {str(price)}฿')
        self.display_response(f'ไอดีที่เติม : {str(uid)}')
 
        try:
            total_price = int(price)
            combinations = self.find_combinations(total_price)
            for combination in combinations:
                self.perform_individual_action(combination, uid)
        except ValueError:
            self.display_response("ราคาไม่ถูกต้อง กรุณากรอกใหม่อีกครั้ง")
 
        self.display_response('เสร็จสิ้น')
 
        self.price_var.set('')
        self.uid_var.set('')
 
    def find_combinations(self, total_price):
        custom_combinations = {
            61: ['49', '12'], 73: ['49', '24'], 99: ['49', '49'], 113: ['89', '24'],
            138: ['89', '49'], 178: ['89', '89'], 197: ['148', '49'], 237: ['148', '89'],
            246: ['148', '49', '49'], 267: ['89', '89', '89'], 344: ['295', '49'],
            384: ['295', '89'], 396: ['295', '89', '12'], 408: ['295', '89', '24'],
            443: ['295', '148'], 539: ['490', '49'], 579: ['490', '89'], 603: ['490', '89', '24'],
            638: ['490', '148'], 687: ['490', '148', '49'], 727: ['490', '148', '89'],
            785: ['490', '295'], 797: ['490', '295', '12'], 834: ['490', '295', '49'],
            874: ['490', '295', '89'], 933: ['490', '295', '148'], 1024: ['975', '49'],
            1064: ['975', '89'], 590: ['295', '295'], 1123: ['975', '148'],
            1172: ['975', '148', '49'], 1212: ['975', '148', '89'], 1270: ['975', '295'],
            1465: ['975', '490'], 1514: ['975', '490', '49'], 1613: ['975', '490', '148'],
            1760: ['975', '490', '295'], 1809: ['975', '490', '295', '49'], 2098: ['975', '975', '148'],
            2440: ['975', '975', '490'], 2588: ['975', '975', '490', '148'], 2735: ['975', '975', '490', '295'],
            2759: ['975', '975', '490', '295', '24'], 2925: ['975', '975', '975'], 3073: ['975', '975', '975', '148'],
            3220: ['975', '975', '975', '295'], 3563: ['975', '975', '975', '490', '148'],
            4195: ['975', '975', '975', '975', '295'], 4875: ['975', '975', '975', '975', '975'],
            1950: ['975', '975'], 3900: ['975', '975', '975', '975'], 1999: ['975', '975', '49'],
            4390: ['975', '975', '975', '975', '490'], 2489: ['975', '975', '490', '49'],
            319: ['295', '24'], 2529: ['975', '975', '490', '89'], 3949: ['975', '975', '975', '975', '49'],
            1662: ['975', '490', '148', '49'], 2245: ['975', '975', '295'], 1319: ['975', '295', '49'], 1554: ['975','490','89'],
            3415: ['975','975','975','490'], 1489: ['975','490','24'], 209: ['148','49','12'], 4538:['975','975','975','975','490','148'],
            160:['148','12'], 3710: ['975','975','975','490','295'], 5365: ['975', '975', '975', '975', '975','490'], 
            9898: ['975', '975', '975', '975', '975','975', '975', '975', '975', '975','148'], 1359: ['975','295','89'],
 
        }
 
        if total_price in custom_combinations:
            return custom_combinations[total_price]
 
        combinations = []
        sorted_prices = sorted(valid_prices, key=lambda x: int(x), reverse=True)
        for price in sorted_prices:
            price_int = int(price)
            if price_int <= total_price:
                combinations.append(price)
                remaining_price = total_price - price_int
                while remaining_price > 0:
                    largest_valid_price = max(p for p in valid_prices if int(p) <= remaining_price)
                    combinations.append(largest_valid_price)
                    remaining_price -= int(largest_valid_price)
                if remaining_price == 0:
                    break
                else:
                    combinations.clear()
        return combinations
 
    def perform_individual_action(self, selected_price, uid):
        if selected_price not in valid_prices:
            self.display_response(f'ราคาที่กรอกไม่ถูกต้อง: {selected_price}')
            return
 
        term_position = (self.position_vars['term'][0].get(), self.position_vars['term'][1].get())
        newterm_position = (self.position_vars['newterm'][0].get(), self.position_vars['newterm'][1].get())
        shell_position = (self.position_vars['shell'][0].get(), self.position_vars['shell'][1].get())
        next_position = (self.position_vars['next'][0].get(), self.position_vars['next'][1].get())
        next2_position = (self.position_vars['next2'][0].get(), self.position_vars['next2'][1].get())
        friend_position = (self.position_vars['friend'][0].get(), self.position_vars['friend'][1].get())
        buy_position = (self.position_vars['buy'][0].get(), self.position_vars['buy'][1].get())
        uid_position = (self.position_vars['UID'][0].get(), self.position_vars['UID'][1].get())
 
        self.display_response(f'กำลังเติมราคา {selected_price}')
 
        pyautogui.moveTo(term_position, duration=self.delay1_var.get())
        pyautogui.click(term_position)
        pyautogui.moveTo(newterm_position, duration=self.delay2_var.get())
        pyautogui.click(newterm_position)
        pyautogui.moveTo(shell_position, duration=self.delay3_var.get())
        pyautogui.click(shell_position)
        pyautogui.moveTo(price_positions[selected_price], duration=self.delay5_var.get())
        pyautogui.click(price_positions[selected_price])
        pyautogui.moveTo(next_position, duration=self.delay4_var.get())
        pyautogui.click(next_position)
        pyautogui.moveTo(next2_position, duration=self.delay4_var.get())
        pyautogui.click(next2_position)
        ##print(price_positions[selected_price])
        pyautogui.moveTo(friend_position, duration=self.delay6_var.get())
        pyautogui.click(friend_position)
        pyautogui.moveTo(uid_position, duration=self.delay7_var.get())
        pyautogui.click(uid_position)
        pyautogui.typewrite(str(uid))
        pyautogui.moveTo(buy_position, duration=self.delay8_var.get())
        pyautogui.click(buy_position)
        time.sleep(float(self.delay9_var.get()))
    def display_response(self, response):
        current_text = self.response_text.get("1.0", tk.END).strip()
        self.response_text.delete("1.0", tk.END)
        self.response_text.insert(tk.END, f"{current_text}\n{response}")
        self.root.update_idletasks()
 
    def reset_display(self):
        self.response_text.delete("1.0", tk.END)
        self.root.update_idletasks()
 
    def capture_position(self, label):
        self.root.withdraw()
        time.sleep(2)
        pos_x, pos_y = pyautogui.position()
        self.position_vars[label][0].set(pos_x)
        self.position_vars[label][1].set(pos_y)
        self.root.deiconify()
 
        changing_prices = label[1:]
        new_pos = (pos_x, pos_y)
        price_positions[changing_prices] = new_pos
 
        print("label", label)
        print("newpos", new_pos)
 
 
def main():
    root = tk.Tk()
    app = App(root)
    root.mainloop()
 
 
if __name__ == "__main__":
    main()