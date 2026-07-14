# question 1
class Device:
    def __init__(self,name):
        self.name = name
    def activate (self):
        print (f"TV {self.name} is playing the home screen")
class SmartTV(Device):
    def __init__(self, name):
        super().__init__(name)
    def activate(self):
        print (f"speakr {self.name} is reaady to play music")
devices = [Device("T"),SmartTV("TV")]
for device in devices:
    device.activate()