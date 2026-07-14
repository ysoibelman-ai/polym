# # question 1
# class Device:
#     def __init__(self,name):
#         self.name = name
#     def activate (self):
#         print (f"TV {self.name} is playing the home screen")
# class SmartTV(Device):
#     def __init__(self, name):
#         super().__init__(name)
#     def activate(self):
#         print (f"speakr {self.name} is reaady to play music")
# devices = [Device("T"),SmartTV("TV")]
# for device in devices:
#     device.activate()

#question 2
class Device:
    def __init__ (self, name):
        self.name = name
    
    def deactivate(self):
        print (f"Device : {self.name} is off")

class SmartLamp (Device):
    def __init__(self, name):
        super().__init__(name)

    def deactivate(self):
        print (f"Lamp: {self.name} is dimming and turning off")

class SmartAC (Device):
    def __init__(self, name):
        super().__init__(name)
    
    def deactivate(self):
        print (f"AC: {self.name} is cooling down and switching off")

ac = SmartAC("myAc")
ac.deactivate()
lmp = SmartLamp("smrtlmp")
lmp.deactivate()


