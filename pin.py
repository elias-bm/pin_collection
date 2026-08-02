import json

#a dictionary is created here and it gets passed to a list in the JSON so the JSON can hold multiple dict (so no duplicate name issues)

class Pin:
    def __init__(self, name=None, edition=None, sale=None, series=None, description=None):
        self.pin = {}
        self.name = name
        self.edition = edition
        self.sale = sale
        self.series = series
        self.description = description
