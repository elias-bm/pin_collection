import json

#a dictionary is created here and it gets passed to a list in the JSON so the JSON can hold multiple dict (so no duplicate name issues)

class Pin:
    def __init__(self, name=None, edition=None, sale=None, series=None, description=None):
        self.pin = []
        self.name = name
        self.edition = edition
        self.sale = sale
        self.series = series
        self.description = description

    def create(self):
        self.value_list = []

        self.name_d = {"Pin Name": self.name}
        self.value_list.append(self.name_d)

        if self.edition != None:
            self.edition_d = {"Edition Type": self.edition}
            self.value_list.append(self.edition_d)

        if self.sale != None:
            self.sale_d = {"Sale Type": self.sale}
            self.value_list.append(self.sale_d)

        if self.series != None:
            self.series_d = {"Series / Collection": self.series}
            self.value_list.append(self.series_d)

        if self.description != None:
            self.description_d = {"Description": self.description}
            self.value_list.append(self.description_d)

        self.pin.extend(self.value_list)
