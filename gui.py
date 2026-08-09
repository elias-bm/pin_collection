import tkinter as tk
import json
from pin import Pin

class WindowPage:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("JasPin")
        self.window.geometry("800x600")

        self.main_frame = tk.Frame(self.window)
        self.add_frame = tk.Frame(self.window)
        self.view_frame = tk.Frame(self.window)
        self.canvas = tk.Canvas(self.add_frame)
        self.input_frame = tk.Frame(self.canvas)

        self.title = tk.Label(self.main_frame, text="JasPin", font=("Arial", 24, "bold"))
        self.view_button = tk.Button(self.main_frame, text="View", width=20, height=5, font=("Arial", 16), command=self.view_page)
        self.add_button = tk.Button(self.main_frame, text="Add", width=20, height=5, font=("Arial", 16), command=self.add_page)
        self.add_back_button = tk.Button(self.add_frame, text="Back", width=10, height=2, font=("Arial", 12), command=self.main_menu)
        self.view_back_button = tk.Button(self.view_frame, text="Back", width=10, height=2, font=("Arial", 12), command=self.main_menu)

        self.scrollbar = tk.Scrollbar(self.add_frame, orient="vertical",command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.bind_all("<Button-4>", lambda event: self.canvas.yview_scroll(-1, "units"))
        self.canvas.bind_all("<Button-5>", lambda event: self.canvas.yview_scroll(1, "units"))
        self.canvas_window = self.canvas.create_window((0,0), window=self.input_frame, anchor="nw")
        self.canvas.bind("<Configure>", lambda event: self.canvas.itemconfig(self.canvas_window, width=event.width))
        self.input_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

    def main_menu(self):
        self.add_frame.pack_forget()
        self.view_frame.pack_forget()
        for widget in self.input_frame.winfo_children():
            widget.destroy()
        self.main_frame.pack(expand=True)

        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_columnconfigure(1, weight=1)
        self.title.grid(row=0, column=0, columnspan=2, pady=35)
        self.view_button.grid(row=1, column=0, padx=5)
        self.add_button.grid(row=1, column=1, padx=5)

    def add_page(self):
        self.main_frame.pack_forget()
        self.add_frame.pack(expand=True, fill="both")
        self.canvas.yview_moveto(0)
        self.add_back_button.pack(anchor="nw", padx=10, pady=10)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.canvas.update_idletasks()
        self.canvas.coords(self.canvas_window, self.canvas.winfo_width() / 2, 0)

        self.canvas.bind_all("<Button-4>", lambda event: self.canvas.yview_scroll(-1, "units"))
        self.canvas.bind_all("<Button-5>", lambda event: self.canvas.yview_scroll(1, "units"))

        self.pin_name_label = tk.Label(self.input_frame, text="Pin Name", font=("Arial", 16, "bold"))
        self.pin_name_label.pack()
        self.pin_name_entry = tk.Entry(self.input_frame)
        self.pin_name_entry.pack(pady=(25,25))
        
        self.edition_type_label = tk.Label(self.input_frame, text="Edition Type", font=("Arial", 16, "bold"))
        self.edition_type_label.pack(pady=(25,0))      
        self.edition_type = tk.StringVar()
        self.open_edition = tk.Radiobutton(self.input_frame, text="Open Edition", font=("Arial", 14), variable=self.edition_type, value="Open Edition")
        self.limited_release = tk.Radiobutton(self.input_frame, text="Limited Release", font=("Arial", 14), variable=self.edition_type, value="Limited Release")
        self.limited_edition = tk.Radiobutton(self.input_frame, text="Limited Edition", font=("Arial", 14), variable=self.edition_type, value="Limited Edition")
        self.artist_proof = tk.Radiobutton(self.input_frame, text="Artist Proof", font=("Arial", 14), variable=self.edition_type, value="Artist Proof")
        self.pre_production = tk.Radiobutton(self.input_frame, text="Pre-Production", font=("Arial", 14), variable=self.edition_type, value="Pre-Production")
        self.fantasy = tk.Radiobutton(self.input_frame, text="Fantasy Pin", font=("Arial", 14), variable=self.edition_type, value="Fantasy")
        self.open_edition.pack()
        self.limited_release.pack()
        self.limited_edition.pack()
        self.artist_proof.pack()
        self.pre_production.pack()
        self.fantasy.pack()
        self.deselect_edition = tk.Button(self.input_frame, text="Clear Selection", command=lambda: self.edition_type.set(""))
        self.deselect_edition.pack()

        self.sale_type_label = tk.Label(self.input_frame, text="Sale Type", font=("Arial", 16, "bold"))
        self.sale_type_label.pack(pady=(25,0))      
        self.sale_type = tk.StringVar()
        self.booster_set = tk.Radiobutton(self.input_frame, text="Booster Set / Pin Set", font=("Arial", 14), variable=self.sale_type, value="Booster Set / Pin Set")
        self.mystery_pouch = tk.Radiobutton(self.input_frame, text="Mystery Pouch", font=("Arial", 14), variable=self.sale_type, value="Mystery Pouch")
        self.mystery_pin = tk.Radiobutton(self.input_frame, text="Mystery Pin", font=("Arial", 14), variable=self.sale_type, value="Mystery Pin")
        self.blind_box = tk.Radiobutton(self.input_frame, text="Blind Box", font=("Arial", 14), variable=self.sale_type, value="Blind Box")
        self.booster_set.pack()
        self.mystery_pouch.pack()
        self.mystery_pin.pack()
        self.blind_box.pack()
        self.deselect_sale = tk.Button(self.input_frame, text="Clear Selection", command=lambda: self.sale_type.set(""))
        self.deselect_sale.pack()

        self.sale_type_label = tk.Label(self.input_frame, text="Series / Collection", font=("Arial", 16, "bold"))
        self.sale_type_label.pack(pady=(25,0)) 

        self.winnie = tk.BooleanVar()
        self.mermaid = tk.BooleanVar()
        self.stitch = tk.BooleanVar()
        self.tinker = tk.BooleanVar()
        self.dumbo = tk.BooleanVar()
        self.princess = tk.BooleanVar()
        self.pixar = tk.BooleanVar()
        self.mickey = tk.BooleanVar()
        self.hidden = tk.BooleanVar()
        self.chicken = tk.BooleanVar()
        self.bear = tk.BooleanVar()
        self.cutesy = tk.BooleanVar()

        tk.Checkbutton(self.input_frame, text="Winnie the Pooh", variable=self.winnie, font=("Arial", 14)).pack()
        tk.Checkbutton(self.input_frame, text="The Little Mermaid", variable=self.mermaid, font=("Arial", 14)).pack()
        tk.Checkbutton(self.input_frame, text="Stitch", variable=self.stitch, font=("Arial", 14)).pack()
        tk.Checkbutton(self.input_frame, text="Tinker Bell", variable=self.tinker, font=("Arial", 14)).pack()
        tk.Checkbutton(self.input_frame, text="Dumbo", variable=self.dumbo, font=("Arial", 14)).pack()
        tk.Checkbutton(self.input_frame, text="Princess", variable=self.princess, font=("Arial", 14)).pack()
        tk.Checkbutton(self.input_frame, text="Pixar", variable=self.pixar, font=("Arial", 14)).pack()
        tk.Checkbutton(self.input_frame, text="Mickey & Friends", variable=self.mickey, font=("Arial", 14)).pack()
        tk.Checkbutton(self.input_frame, text="Hidden Mickey", variable=self.hidden, font=("Arial", 14)).pack()
        tk.Checkbutton(self.input_frame, text="Chicken Little", variable=self.chicken, font=("Arial", 14)).pack()
        tk.Checkbutton(self.input_frame, text="Brother Bear", variable=self.bear, font=("Arial", 14)).pack()
        tk.Checkbutton(self.input_frame, text="Cutesy", variable=self.cutesy, font=("Arial", 14)).pack()

        self.description_label = tk.Label(self.input_frame, text="Description", font=("Arial", 16, "bold"))
        self.description_label.pack(pady=(25,0)) 
        self.description = tk.Text(self.input_frame, width=40, height=10)
        self.description.pack()

        self.done_frame = tk.Frame(self.input_frame)
        self.done_frame.pack(pady=(25,25))
        self.done_button = tk.Button(self.done_frame, text="Done", font=("Arial", 16, "bold"), command=self.done_button_click)
        self.done_button.grid(row=0, column=0)

    def done_button_click(self):
        if self.pin_name_entry.get() == "":
          self.error = tk.Label(self.done_frame, text="Enter a pin name", font=("Arial", 14), fg="red")
          self.error.grid(row=0, column=1, padx=10)
          self.error.after(2000, self.error.destroy)
          return

        self.series = []
        self.check = False

        if self.winnie.get():
            self.series.append("Winnie the Pooh")
            self.check = True
        if self.mermaid.get():
            self.series.append("The Little Mermaid")
            self.check = True
        if self.stitch.get():
            self.series.append("Stitch")
            self.check = True
        if self.tinker.get():
            self.series.append("Tinker Bell")
            self.check = True
        if self.dumbo.get():
            self.series.append("Dumbo")
            self.check = True
        if self.princess.get():
            self.series.append("Princess")
            self.check = True
        if self.pixar.get():
            self.series.append("Pixar")
            self.check = True
        if self.mickey.get():
            self.series.append("Mickey & Friends")
            self.check = True
        if self.hidden.get():
            self.series.append("Hidden Mickey")
            self.check = True
        if self.chicken.get():
            self.series.append("Chicken Little")
            self.check = True
        if self.bear.get():
            self.series.append("Brother Bear")
            self.check = True
        if self.cutesy.get():
            self.series.append("Cutesy")
            self.check = True
        if self.check == False:
            self.series = None

        self.edition_value = self.edition_type.get()
        if self.edition_value == "":
            self.edition_value = None
        self.sale_value = self.sale_type.get()
        if self.sale_value == "":
            self.sale_value = None
        self.description_value = self.description.get("1.0", "end-1c")
        if self.description_value == "":
            self.description_value = None

        pin = Pin(
            name=self.pin_name_entry.get(),
            edition=self.edition_value,
            sale=self.sale_value,
            series=self.series,
            description=self.description_value
        )

        pin.create()
        pin.save()
        
    def view_page(self):
        self.main_frame.pack_forget()
        self.view_frame.pack(expand=True, fill="both")
        self.view_back_button.pack(anchor="nw", padx=10, pady=10)

        if not hasattr(self, "view_canvas"):
            self.view_canvas = tk.Canvas(self.view_frame)

            self.view_scrollbar = tk.Scrollbar(self.view_frame, orient="vertical", command=self.view_canvas.yview)
            self.view_canvas.configure(yscrollcommand=self.view_scrollbar.set)
            self.view_scrollbar.pack(side="right", fill="y")
            self.view_canvas.pack(side="left", fill="both", expand=True)
            self.pin_list_frame = tk.Frame(self.view_canvas)
            self.view_canvas_window = self.view_canvas.create_window((0, 0), window=self.pin_list_frame, anchor="nw")
            self.view_canvas.bind("<Configure>", lambda event: self.view_canvas.itemconfig(self.view_canvas_window, width=event.width))
            self.pin_list_frame.bind("<Configure>", lambda e: self.view_canvas.configure(scrollregion=self.view_canvas.bbox("all")))

        self.view_canvas.bind_all("<Button-4>", lambda event: self.view_canvas.yview_scroll(-1, "units"))
        self.view_canvas.bind_all("<Button-5>", lambda event: self.view_canvas.yview_scroll(1, "units"))
        self.view_canvas.yview_moveto(0)

        pins = self.load_pins()

        row = 0
        if pins:
            for pin in pins:
                if row == 0:
                    tk.Label(self.pin_list_frame, text="", font=("Arial", 24, "bold"), height=1).grid(row=row, column=0)
                    row += 1
                else:
                    tk.Label(self.pin_list_frame, text="---------------------------", font=("Arial", 24, "bold"), height=2).grid(row=row, column=0, sticky="e")
                    tk.Label(self.pin_list_frame, text="---------------------------", font=("Arial", 24, "bold"), height=2).grid(row=row, column=1, sticky="w")
                    row += 1
                for data in pin:
                    for key, value in data.items():
                        if isinstance(value, list):
                            tk.Label(self.pin_list_frame, text=key, font=("Arial", 24, "bold")).grid(row=row, column=0, padx=25, sticky="w")
                            for series in value:
                                tk.Label(self.pin_list_frame, text=series, font=("Arial", 24)).grid(row=row, column=1, padx=25, sticky="w")
                                row += 1
                        else:
                            tk.Label(self.pin_list_frame, text=key, font=("Arial", 24, "bold")).grid(row=row, column=0, padx=25, sticky="w")
                            tk.Label(self.pin_list_frame, text=value, font=("Arial", 24)).grid(row=row, column=1, padx=25, sticky="w")
                            row += 1

    def load_pins(self):
        try:
            with open("data.json", "r") as file:
                pins = json.load(file)
            return pins
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            print("Error: data.json has invalid formatting")
            return []

def main_gui():
    jaspin = WindowPage()
    jaspin.main_menu()
    jaspin.window.mainloop()
