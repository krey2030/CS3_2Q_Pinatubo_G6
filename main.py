"""By Kurt Ashe Rey. Intal
description example:
※Text effects, time module, and os module for emphasis and style
※Reuses FA3_Pinatubo_Rey.Intal.py and upgrades it
※[PROGRAM REQUIREMENTS MET?]
 → collection: Lab Inventory
 → Main class: Tray
 → Has: Beakers
 → add: Should add liquid in 1-5 beakers
 → getBy1: getting temperature from specific beaker
 → getBy2: getting pH
 → getAll: all details of all beakers in one or all tray
 → removeBy: empties one or all beakers in a tray
 → count: count the filled beakers in a tray
 → Extra:
  → removeAll 
 → "individual" class is the filled beaker
 → __str__(): shows the name if the selected beaker in a selected tray

 → "main" file: the one to be ran, like the program_run() function
 → file 1: the one that would create／elete the tray and beaker, and defines they are glassware
 → file 2: the one that would give information for beakers

※※Download the whole repository since it imports other files※※
Title for program kasi i am muon themed, and explanation on how to use program  
"""
from os import system as sys #makes it simple
import time
from important_module import *
#from quiambao import *#the one that would create／delete the tray and beaker, and defines they are glassware
#from _lastname2_ import *#the one that would give information for beakers

#the one that would give information for beakers
from abc import *   
class Sensor(ABC):
    @abstractmethod
    def get_reading(self):#the getBy function
        None#my preference rather than pass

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

#the one that would create／delete the tray and beaker, and defines they are glassware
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
            else:Sensor().get_reading(self)#without the parenthesis, it doesnt work; also intentional error
        
    def __str__(self):
        if self.filled:return f"Filled {effect(3)}{self.object_type}{effect(23)} Beaker labeled {effect(1)}{self.varname}{effect(22)}"
        else:return f"{effect(1)}Empty {effect(3)}{self.object_type}{effect(23)} Beaker{effect(22)}"

class Tray:
    def __init__(self):
        print(f"{effect(22)}{effect(3)}A tray was organized into existence in the inventory.{effect(23)}")
        self.beakers = [Beaker() for _ in range(5)]
        print(f"A {Beaker().object_type} beaker was composed by the tray.")
    def __del__(self):
        del self.beakers
        print(f"{effect(3)}The beakers from the tray is lost into the system. You can't see it in the inventory anymore..\n{effect(23)}")#To avoid duplicates. is this foreshadowing a future game.

        
def Program_run():#starts program and simple explanation
    sys("cls")
    time.sleep(0.5)
    print(f"You opened 『{effect(1)}Unstably Living Beakers:{effect(22)} {effect(3)}Mu-own [laboratory final?]{effect(23)}』 program. This program is a system that handles beakers in a tray collection in the inventory.")
    time.sleep(0.5)
    print(f"You can organize a tray into existence that will compose 5 beakers. You can delete the tray and view the trays too.")
    time.sleep(0.5)
    print(f"The beakers are unstably living⏳, and travels vast distances, just like a 𝓂 𝓊𝑜𝓃 ⚛. They travel so vast they can get lost into the system.")
    time.sleep(0.5)
    print(f"The beakers can be filled with a liquid; the liquid must have 7 properties:")
    time.sleep(0.5)
    print(f"{effect(1)}pH{effect(22)}, {effect(1)}Temp{effect(22)}erature, Viscosity【{effect(1)}η{effect(22)}】, {effect(1)}Vol{effect(22)}ume, {effect(1)}Mass{effect(22)}, and Density【{effect(1)}ρ{effect(22)}】. You can use a {effect(1)}sensor{effect(22)} that could check for each properties of liquid.")#main point of FA3
    time.sleep(0.5)
    print(f"{effect(3)}...Yes, the tray itself will compose the beakers. When the tray is deleted, the beakers would also be lost.\n")
    time.sleep(0.5)
    trays = []
    while True:#Example Input
        print(f"{effect(22)}Input {effect(1)}{effect(3)}y{effect(22)}{effect(23)} to create a tray, {effect(1)}{effect(3)}x{effect(22)}{effect(23)} to delete a tray, {effect(1)}{effect(3)}f{effect(22)}{effect(23)} to fill a beaker, {effect(1)}{effect(3)}s{effect(22)}{effect(23)} to sense a beaker.")
        inventory = input(f"Input {effect(1)}{effect(3)}v{effect(22)}{effect(23)} to view current trays. Otherwise, program would be terminated.{effect(1)}{effect(3)}").lower()
        time.sleep(0.5)
        if inventory == "y":#create a tray
            varname = input(f"\n{effect(22)}{effect(23)}Name your tray with a unique name.\nIf it is not unique. it would replace the first tray.\n{effect(1)}")
            trays.append(varname)
            globals()[varname] = Tray()
            trays = list(dict.fromkeys(trays))
            time.sleep(0.5)
        
        elif inventory == "x":#delete a tray
            print()
            while True:
                try:traydel = int(input(f"{effect(22)}{effect(23)}How many trays would you delete?\n"))
                except ValueError:print(f"{effect(3)}Please input an integer.")
                else:
                    if traydel < 0:print(f"{effect(3)}Please input a non-negative number.")
                    else:break
            time.sleep(0.4)
            for indivtray in range(traydel):
                try:print(f"Tray {effect(1)}{trays[0]}{effect(22)} has been deleted.")
                except IndexError:None
                else:
                    del globals()[trays[0]]
                    trays.pop(0)
                    time.sleep(0.4)
            else:print(f"Can't delete any more trays.\n")
        
        elif inventory == "f":#fill beakers in a tray
            _ = False#minimizes indentation
            try:pH = float(input(f"{effect(22)}{effect(23)}Input the pH of the liquid.{effect(1)}\n"))#no limit, set of all integer／decimal number
            except ValueError:#Pressure
                print(f"{effect(22)}{effect(3)}The pH must be an integer／decimal number between 0-14.{effect(23)}")
                time.sleep(0.1)
            
            else:#Temperature
                try:Temp = float(input(f"{effect(22)}{effect(23)}Input the temperature of the liquid.【Only in °C】{effect(1)}\n"))
                except ValueError:
                    print(f"{effect(22)}{effect(3)}The temperature must be an integer／decimal number.{effect(23)}")
                    time.sleep(0.1)
                else:
                    if Temp > -273.15:_ = True
                    else:print(f"{effect(22)}{effect(3)}The temperature must be more than -273.15°C.{effect(23)}")
            if _:#Viscosity
                try:η = float(input(f"{effect(22)}{effect(23)}Input the viscosity of the liquid.【In kg/m·s², equivalent to N·s/m², Pa·s, Pl】{effect(1)}\n"))
                except ValueError:
                    print(f"{effect(22)}{effect(3)}The viscosity must be an integer／decimal number.{effect(23)}")
                    time.sleep(0.1)
                else:
                    if η > 0:_ = True
                    elif η == 0:#weird, skips all other properties for a weird result
                        _ = 2
                        time.sleep(1.6)
                    else:print(f"{effect(22)}{effect(3)}The viscosity must be above 0.{effect(23)}")
            if _:#Volume
                try:Vol = float(input(f"{effect(22)}{effect(23)}Input the volume of the liquid.【In mL, equivalent to cm³】{effect(1)}\n"))
                except ValueError:
                    print(f"{effect(22)}{effect(3)}The volume must be an integer／decimal number.{effect(23)}")
                    time.sleep(0.1)
                else:
                    if Vol > 0:_ = True
                    else:print(f"{effect(22)}{effect(3)}The volume must be above 0.{effect(23)}")
            if _:#Mass
                try:Mass = float(input(f"{effect(22)}{effect(23)}Input the mass of the liquid.【In g】{effect(1)}\n"))
                except ValueError:
                    print(f"{effect(22)}{effect(3)}The mass must be an integer／decimal number.{effect(23)}")
                    time.sleep(0.1)
                else:
                    if Mass > 0:_ = True
                    else:print(f"{effect(22)}{effect(3)}The mass must be above 0.{effect(23)}")

            if _:#Tray picking
                print(f"{effect(22)}{effect(23)}List of trays:")
                for tray in trays:print(f"{effect(1)}{tray}{effect(22)}")
                trayview1 = input(f"Input the tray to fill its beakers with.\n{effect(1)}")
                try:trays.index(trayview1)
                except ValueError:print(f"{effect(22)}{effect(3)}There is no {effect(1)}{trayview1}{effect(22)} in the trays. No beakers were filled.{effect(23)}")
                else:
                    while _:#Number of beakers
                        try:fills = int(input(f"{effect(22)}{effect(23)}Input the number of beakers to fill. You can only fill one tray.{effect(1)}\n"))#In a more advanced Lab Inventory System, the user might be able to input a different glassware
                        except ValueError:
                            print(f"{effect(22)}{effect(3)}Please input a whole number.{effect(23)}")
                            time.sleep(0.1)
                        else:
                            filledcount=0#filled beaker counter
                            for i in globals()[trayview1].beakers:
                                if i.filled:filledcount+=1
                            if fills < 0:
                                print(f"{effect(22)}{effect(3)}Please input a whole number.{effect(23)}")
                                time.sleep(0.1)
                            elif fills > (5-filledcount):
                                print(f"{effect(22)}{effect(3)}You cannot input more than {5-filledcount} beakers. Please input a number between 0-{5-filledcount}.{effect(23)}")
                            else:break

                    if _ == 1:#Makes the object
                        for fill in range(filledcount, fills):#It won't replace already filled beakers now!!!
                            varname = input(f"\n{effect(23)}{effect(22)}Add a {effect(1)}label{effect(22)} to your beaker—it must be unique.\nIf it is not unique, it would be skipped.\n{effect(1)}")
                            for i in globals()[trayview1].beakers:
                                if i == varname:
                                    break
                            else:globals()[trayview1].beakers[fill].fill(varname, Temp, pH, η, Vol, Mass)#Makes the object
                    elif fills == 1:#the only case is 2 since 0 makes all this not happen
                        print(f"{effect(22)}{effect(3)}The beaker has been filled without information on the rest of properties; we don't need those.")
                        time.sleep(1)
                        print(f"The \"liquid\" starts to creep out the surface of the beaker. It's a superfluid!")
                        time.sleep(0.2)
                        print(f"The next thing you know, the beaker is empty! No beaker was filled.")
                    else:#accurate plural
                        print(f"{effect(22)}{effect(3)}The beakers have been filled without information on the rest of properties; we don't need those.")
                        time.sleep(1)
                        print(f"The \"liquid\" starts to creep out the surface of the beakers. It's a superfluid!!")
                        time.sleep(0.2)
                        print(f"The next thing you know, all the beakers are empty! No beakers were filled.")

        elif inventory == "s":#sense a beaker in a tray
            print(f"\n{effect(22)}{effect(23)}Input:\n{effect(1)}{effect(3)}Temp{effect(22)}{effect(23)} to check the temperature of the liquid in a beaker\n{effect(1)}{effect(3)}pH{effect(22)}{effect(23)} to check the pH")
            print(f"{effect(1)}{effect(3)}η{effect(22)}{effect(23)} to check the viscosity\n{effect(1)}{effect(3)}Vol{effect(22)}{effect(23)} to check the volume")
            SenseType = input(f"{effect(1)}{effect(3)}Mass{effect(22)}{effect(23)} to check the mass; and\n{effect(1)}{effect(3)}ρ{effect(22)}{effect(23)} to check the density\nusing their respective sensors.{effect(1)}{effect(3)}").lower()#inputting nothing will sense it generally...
            print(f"{effect(22)}{effect(23)}List of trays:")
            for tray in trays:print(f"{effect(1)}{tray}{effect(22)}")
            traysense1 = input(f"{effect(22)}{effect(23)}Input the tray to sense a beaker of.\n{effect(1)}")
            try:trays.index(traysense1)
            except ValueError:print(f"{effect(22)}{effect(3)}There is no {effect(1)}{traysense1}{effect(22)} in the trays. No beakers were filled.{effect(23)}")
            else:
                print(f"{effect(1)}{effect(3)}{traysense1}{effect(22)}{effect(23)} has:{effect(22)}")
                for _ in globals()[traysense1].beakers:
                    print(_)
                beakersense1 = input(f"{effect(22)}Input the label of the unique beaker to sense.\n{effect(1)}")
                for _ in range(len(globals()[traysense1].beakers)):
                    if globals()[traysense1].beakers[_].varname == beakersense1:break
                else:
                    _=-1
                    print(f"{effect(22)}{effect(3)}There is no unique {effect(1)}{beakersense1}{effect(22)} in the trays. No beakers were filled.{effect(23)}")
                if _ != -1:globals()[traysense1].beakers[_].sense(SenseType)
    
        elif inventory == "v":#view all tray details
            print()
            if len(trays) == 1:print(f"{effect(22)}{effect(23)}There is just a tray.")
            elif len(trays) == 0:print(f"{effect(22)}{effect(23)}Not a tray there are.")
            else:print(f"{effect(22)}{effect(23)}There are {len(trays)} trays.")
            for indivtray in trays:
                print(f"{effect(1)}{effect(3)}{indivtray}{effect(22)}{effect(23)} has:{effect(22)}")
                for _ in globals()[indivtray].beakers:
                    print(_)
        
        else:break#ends program
    print(f"{effect(3)}Program terminated.{effect(22)}")
    time.sleep(1)
    sys("cls")#"cls" for VSCode, "clear" for onlinegdb
    print(f"{effect(3)}Program terminated.{effect(22)}")

if __name__ == "__main__":Program_run()
