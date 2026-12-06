#Kianne Margarette Quiambao
from extra_features import *

class Glassware:
    def __init__(self, object_type="Glassware"):
        self.object_type = object_type

class Beaker(Glassware):
    def __init__(self, object_type="Glassware"):
        super().__init__(object_type)
        self.filled = False
        self.varname = None

    def fill(self, varname, Temp, pH, η, Vol, Mass):
        self.varname = varname
        self.Temp = Temp
        self.pH = pH
        self.η = η
        self.Vol = Vol
        self.Mass = Mass
        self.filled = True

    def sense(self, SenseType):
        if self.filled:
            if SenseType == "temp":TempSensor.get_reading(self)
            elif SenseType == "ph":PHSensor.get_reading(self)
            elif SenseType == "η":ηSensor.get_reading(self)
            elif SenseType == "Vol":VolMeasure.get_reading(self)
            elif SenseType == "mass":MassMeasure.get_reading(self)
            elif SenseType == "ρ":ρCalc.get_reading(self)
            else:None#tanggalin none when fixing it
                """ → IF NOT LET THE ERROR HAPPEN
                try: Sensor().get_reading(self)#without the parenthesis, it doesnt work; also intentional error  
                except TypeError:print(f"{effect(3)}Can't instantiate abstract class Sensor with abstract method get_reading{effect(23)}"
                """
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

