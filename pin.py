import json

class Pin:
    def __init__(self, name=None, edition=None, sale=None, series=None, description=None):
        self.pin = []
        self.name = name
        self.edition = edition
        self.sale = sale
        self.series = series
        self.description = description

    def create(self):
        self.name_d = {"Pin Name": self.name}
        self.pin.append(self.name_d)

        if self.edition != None:
            self.edition_d = {"Edition Type": self.edition}
            self.pin.append(self.edition_d)

        if self.sale != None:
            self.sale_d = {"Sale Type": self.sale}
            self.pin.append(self.sale_d)

        if self.series != None:
            self.series_d = {"Series / Collection": self.series}
            self.pin.append(self.series_d)

        if self.description != None:
            self.description_d = {"Description": self.description}
            self.pin.append(self.description_d)

    def save(self):
        try:
            with open("data.json", "r") as file:
                pins = json.load(file)
        except FileNotFoundError:
            pins = []
        except json.JSONDecodeError:
            print("Error: data.json has invalid formatting")
            return

        pins.append(self.pin)

        with open("data.json", "w") as file:
            json.dump(pins, file, indent=4)
