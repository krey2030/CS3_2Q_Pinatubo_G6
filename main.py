"""Kurt Ashe Rey. Intal
※Table of Contents
Lines 1 ~ 24— Table of Contents and important message
Lines 27 ~ 30 — Imports
Function at line 32 — Main program
Lines 69~73 — Description
Lines 52~57 — Case: creating a tray
Lines 59~75 — Case: deleting a tray
Lines 77~161 — Case: filling beakers in a tray
Lines 79~82 — Getting the information for pH
Lines 83~90 — Getting the information for Temperature
Lines 91~101 — Getting the information for Viscosity
Lines 102~109 — Getting the information for Volume
Lines 110~117 — Getting the information for Mass
Lines 119~124 — Picking which Tray
Lines 125~140 — Inputting how many beakers to fill in the tray
Lines 142~148 — Make the object; uses the imported class
Lines 149~160 — Weird phenomenon...
Lines 162~181 — Case: Using sensor on a filled beaker to get information on property
Lines 183~191 — Case: Viewing all empty beakers and filled beakers and the names of filled beakers in all trays
Lines 201 ~ 233 — End message, and necessities for rubrics

※Reuses FA3_Pinatubo_Rey.Intal.py and upgrades it
※※Download the whole repository since it imports other files※※
"""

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
 → file 1: the one that would create/delete the tray and beaker, and defines they are glassware
 → file 2: the one that would give information for beakers

※※Download the whole repository since it imports other files※※
Title for program [also we should have a theme by default i am muon-themed]
"""


from os import system as sys #makes it simple
import time
from extra_features import *
from quiambao import *#the one that would create／delete the tray and beaker, and defines they are glassware
        
def Program_run():#starts program and simple explanation
    sys("clear")
    time.sleep(0.5)
    print(f"You opened 『{effect(1)}Unstably Living Beakers:{effect(22)} {effect(3)}Mu-own Laboratory{effect(23)}』 program. This program is a system that handles beakers in a tray collection in the inventory.")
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
            varname = input(f"\n{effect(22)}{effect(23)}Name your tray with a unique name.\nIf it is not unique. it would replace the first tray.\n{effect(1)}").strip()
            if not varname:
                print(f"{effect(3)}A tray must have a name.{effect(23)}")
            elif varname in trays:
                print(f"{effect(22)}{effect(3)}A tray with that name already exists. Please use a unique name.{effect(23)}")
            else:
                trays.append(varname)
                globals()[varname] = Tray()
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
                except IndexError:break
                else:
                    del globals()[trays[0]]
                    trays.pop(0)
                    time.sleep(0.4)
            print(f"Can't delete any more trays.\n")
        
        elif inventory == "f":#fill beakers in a tray
            _ = False#minimizes indentation
            try:pH = float(input(f"{effect(22)}{effect(23)}Input the pH of the liquid.{effect(1)}\n"))
            except ValueError:#Pressure
                print(f"{effect(22)}{effect(3)}The pH must be an integer／decimal number between 0-14.{effect(23)}")
                time.sleep(0.1)
            else:#Temperature
                if not 0 <= pH <= 14:
                    print(f"{effect(22)}{effect(3)}The pH must be between 0-14.{effect(23)}")
                else:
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
            if _ == 1:#Volume
                try:Vol = float(input(f"{effect(22)}{effect(23)}Input the volume of the liquid.【In mL, equivalent to cm³】{effect(1)}\n"))
                except ValueError:
                    print(f"{effect(22)}{effect(3)}The volume must be an integer／decimal number.{effect(23)}")
                    time.sleep(0.1)
                else:
                    if Vol > 0:_ = True
                    else:print(f"{effect(22)}{effect(3)}The volume must be above 0.{effect(23)}")
            if _ == 1:#Mass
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
                    filledcount = sum(1 for i in globals()[trayview1].beakers if i.filled)
                    emptycount = 5-filledcount
                    if emptycount == 0:
                        print(f"{effect(22)}{effect(3)}There are no empty beakers left in this tray.{effect(23)}")
                        continue
                    while True:#Number of beakers
                        try:fills = int(input(f"{effect(22)}{effect(23)}Input the number of beakers to fill. You can only fill one tray.{effect(1)}\n"))
                        except ValueError:
                            print(f"{effect(22)}{effect(3)}Please input a whole number.{effect(23)}")
                            time.sleep(0.1)
                        else:
                            if fills < 0:
                                print(f"{effect(22)}{effect(3)}Please input a whole number.{effect(23)}")
                                time.sleep(0.1)
                            elif fills > emptycount:
                                print(f"{effect(22)}{effect(3)}You cannot input more than {emptycount} beakers. Please input a number between 0-{emptycount}.{effect(23)}")
                            else:break

                    if _ == 1:#Makes the object
                        filled = 0
                        for fill in range(len(globals()[trayview1].beakers)):#It won't replace already filled beakers now!!!
                            if filled == fills:break
                            if not globals()[trayview1].beakers[fill].filled:
                                varname = input(f"\n{effect(23)}{effect(22)}Add a {effect(1)}label{effect(22)} to your beaker—it must be unique.\nIf it is not unique, it would be skipped.\n{effect(1)}").strip()
                                if not varname:
                                    print(f"{effect(22)}{effect(3)}The label cannot be empty. This beaker was skipped.{effect(23)}")
                                    continue
                                for existingtray in trays:
                                    for i in globals()[existingtray].beakers:
                                        if i.filled and i.varname == varname:
                                            break
                                    else:
                                        continue
                                    break
                                else:
                                    globals()[trayview1].beakers[fill].fill(varname, Temp, pH, η, Vol, Mass)
                                    filled += 1
                                    continue
                                print(f"{effect(22)}{effect(3)}That label already exists. This beaker was skipped.{effect(23)}")
                        if filled < fills:
                            print(f"{effect(22)}{effect(3)}Only {filled} beaker(s) were filled because some labels were skipped.{effect(23)}")
                    elif _ == 2:#the only case is 2 since 0 makes all this not happen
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
            SenseType = input(f"{effect(1)}{effect(3)}Mass{effect(22)}{effect(23)} to check the mass; and\n{effect(1)}{effect(3)}ρ{effect(22)}{effect(23)} to check the density\nusing their respective sensors.{effect(1)}{effect(3)}").strip().lower()
            print(f"{effect(22)}{effect(23)}List of trays:")
            for tray in trays:print(f"{effect(1)}{tray}{effect(22)}")
            traysense1 = input(f"{effect(22)}{effect(23)}Input the tray to sense a beaker of.\n{effect(1)}")
            try:trays.index(traysense1)
            except ValueError:print(f"{effect(22)}{effect(3)}There is no {effect(1)}{traysense1}{effect(22)} in the trays. No beakers were filled.{effect(23)}")
            else:
                print(f"{effect(1)}{effect(3)}{traysense1}{effect(22)}{effect(23)} has:{effect(22)}")
                for _ in globals()[traysense1].beakers:
                    print(_)
                beakersense1 = input(f"{effect(22)}Input the label of the unique beaker to sense.\n{effect(1)}").strip()
                for _ in range(len(globals()[traysense1].beakers)):
                    if globals()[traysense1].beakers[_].varname == beakersense1 and globals()[traysense1].beakers[_].filled:break
                else:
                    _=-1
                    print(f"{effect(22)}{effect(3)}There is no unique {effect(1)}{beakersense1}{effect(22)} in the trays. No beakers were filled.{effect(23)}")
                if _ != -1:
                    if SenseType in ("temp", "ph", "η", "vol", "mass", "ρ"):
                        globals()[traysense1].beakers[_].sense(SenseType)
                    else:
                        print(f"{effect(22)}{effect(3)}Please input a valid sensor property.{effect(23)}")
    
        elif inventory == "v":#view all tray details
            print()
            if len(trays) == 1:print(f"{effect(22)}{effect(23)}There is just a tray.")
            elif len(trays) == 0:print(f"{effect(22)}{effect(23)}Not a tray there are.")
            else:print(f"{effect(22)}{effect(23)}There are {len(trays)} trays.")
            for indivtray in trays:
                print(f"{effect(1)}{effect(3)}{indivtray}{effect(22)}{effect(23)} has:{effect(22)}")
                for _ in globals()[indivtray].beakers:
                    print(_)
        
        else:break
    print(f"{effect(3)}Program terminated.{effect(22)}")
    time.sleep(1)
    sys("clear")#"cls" for VSCode, "clear" for onlinegdb
    print(f"{effect(3)}Program terminated.{effect(22)}")

if __name__ == "__main__":Program_run()

"""
• It is long enough so I included Table of Contents.

Following Specifications:
 1.a system that handles a collection of Beaker in a Tray
 2.A Tray "has a" beakers; at the same time beakers "has a" properties
 3.→Can add trays, and add liquid to beakers in a tray
   →Can get a specific detail of a beaker in a tray using a sensor
   →Can view all empty beakers in all trays, and see the names of all filled beakers
   →Can remove trays
   →counts the number of trays, and there is a set amount of beakers in each tray
 4.individual class is the beaker
  →Once filled, it gets 6 properties:Temperature 【Temp】, pH, Viscosity【η】, Volume 【Vol】, Mass, and its own unique name 【varname】
  →Implements __str__() function, that returns whether the beaker is filled or not, and if filled, the name
 5.Main file runs program, where user can do all stuff
  →All specifications already referred in 3
  →The program would loop unless an input that doesn't do any action, it would finally end. The user is also informed.

Working with multiple files:
    →main file imports the other file, and my file for text emphasis
    →other files also imports my file for text emphasis
    →my file contains unused classes/functions, but is used in different repositories, and is detached from this assessment
    →individual name is present

Following Rubrics:
  →Main program imports both classes, and menu loops after doing an action
  →Container class is the tray and beakers....
  →Individual class is the Sensors..? mostly probably
  
• A project under "Spider Commuons" which is like my new "company name", and is a collaboration too
• Has title for program kasi i am muon themed, and explanation on how to use program  
"""
