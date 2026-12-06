#edited this part

class Glassware:
    def __init__(self, object_type="Glassware"):
        self.object_type = object_type

class Beaker(Glassware):
    def __init__(self, object_type="Glassware"):
        super().__init__(object_type)
        self.filled = False
        self.varname = None

    def fill(self, varname, Temp, pH, property3=None, property4=None, property5=None):
        self.Temp = Temp
        self.pH = pH
        self.filled = True
        self.varname = varname

    def sense(self, SenseType):
        if self.filled:
            if SenseType == "temp":
                TempSensor.get_reading(self)
            elif SenseType == "ph":
                PHSensor.get_reading(self)
            else:
                print("Invalid sensor type.")

    def __str__(self):
        if self.filled:
            return f"Filled {effect(3)}{self.object_type}{effect(23)} Beaker labeled {effect(1)}{self.varname}{effect(22)}"
        else:
            return f"{effect(1)}Empty {effect(3)}{self.object_type}{effect(23)} Beaker{effect(22)}"


class Tray:
    def __init__(self):
        print(f"{effect(22)}{effect(3)}A tray was organized into existence in the inventory.{effect(23)}")
        self.beakers = [Beaker() for _ in range(5)]
        print(f"A {Beaker().object_type} beaker was composed by the tray.")

    def __del__(self):
        del self.beakers
        print(f"{effect(3)}The beakers from the tray is lost into the system. You can't see it in the inventory anymore..\n{effect(23)}")

