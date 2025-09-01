# Base class: Device
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Derived class: Smartphone (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery_life):
        # Call the constructor of the base class
        super().__init__(brand, model)
        self.storage = storage          # in GB
        self.battery_life = battery_life # in hours

    # Method: make a call
    def make_call(self, number):
        return f"📞 Calling {number} from {self.device_info()}..."

    # Method: check battery
    def check_battery(self):
        return f"🔋 Battery life: {self.battery_life} hours remaining"

    # Method: upgrade storage (encapsulation example)
    def upgrade_storage(self, new_storage):
        if new_storage > self.storage:
            self.storage = new_storage
            return f"✅ Storage upgraded to {self.storage}GB"
        else:
            return "❌ New storage must be greater than current storage"


# Example usage
phone1 = Smartphone("Samsung", "Galaxy S22", 128, 20)
phone2 = Smartphone("Apple", "iPhone 14", 256, 18)

print(phone1.device_info())     # From base class
print(phone1.make_call("0711223366"))
print(phone1.check_battery())
print(phone1.upgrade_storage(256))

print(phone2.device_info())
print(phone2.make_call("0755667788"))
