class Pin:
    def __init__(self):
        self.pin = {}
        self.pin_types = {
            0: "Open Edition",
            1: "Limited Release",
            2: "Limited Edition"
        }
        self.collection = []
        
    def add_pin(self):
        name = input("Enter Pin Name: ")
        pin_type = self.pin_type_manager()
        collection = input("Enter Collection: ")
        info = [pin_type, collection]
        self.pin[name] = info
        return self.pin
    
    def pin_type_manager(self):
        while True:
            print(self.pin_types)
            pin_type_number = int(input("Enter Pin Type Number: "))
            if pin_type_number in self.pin_types:
                return self.pin_types[pin_type_number]
            print("Try a Valid Number")
