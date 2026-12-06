#the one that would give information for beakers
from abc import *   
class Sensor(ABC):
    @abstractmethod
    def get_reading(self):#the getBy function
        None#my preference rather than pass [Yaz you can make it pass if you want, otherwise remove this comment]

class TempSensor(Sensor):
    def get_reading(self):print(f"{effect(22)}{effect(23)}The temperature in beaker {effect(1)}{self.varname}{effect(22)} is {effect(1)}{self.Temp}°C.{effect(22)}")
class PHSensor(Sensor):
    def get_reading(self):print(f"{effect(22)}{effect(23)}The pH in beaker {effect(1)}{self.varname}{effect(22)} is {effect(1)}{self.pH}{effect(22)}")
class ηSensor(Sensor):
    def get_reading(self):print(f"{effect(22)}{effect(23)}The Viscosity in beaker {effect(1)}{self.varname}{effect(22)} is {effect(1)}{self.η}kg/m·s²{effect(22)}")
class VolMeasure(Sensor):
    def get_reading(self):print(f"{effect(22)}{effect(23)}The Volume in beaker {effect(1)}{self.varname}{effect(22)} is {effect(1)}{self.Vol}mL{effect(22)}")
class MassMeasure(Sensor):
    def get_reading(self):print(f"{effect(22)}{effect(23)}The Mass in beaker {effect(1)}{self.varname}{effect(22)} is {effect(1)}{self.Mass}g{effect(22)}")
class ρCalc(Sensor):
    def get_reading(self):print(f"{effect(22)}{effect(23)}The Density in beaker {effect(1)}{self.varname}{effect(22)} is {effect(1)}{self.Mass/self.Vol}g/mL{effect(22)}")
"""
