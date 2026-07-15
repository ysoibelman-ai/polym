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
# class Device:
#     def __init__ (self, name):
#         self.name = name
    
#     def deactivate(self):
#         print (f"Device : {self.name} is off")

# class SmartLamp (Device):
#     def __init__(self, name):
#         super().__init__(name)

#     def deactivate(self):
#         print (f"Lamp: {self.name} is dimming and turning off")

# class SmartAC (Device):
#     def __init__(self, name):
#         super().__init__(name)
    
#     def deactivate(self):
#         print (f"AC: {self.name} is cooling down and switching off")

# ac = SmartAC("myAc")
# ac.deactivate()
# lmp = SmartLamp("smrtlmp")
# lmp.deactivate()


# # question 3
# class Device:
#     def __init__(self,name,is_on):
#         self.name = name
#         self.is_on = is_on

#     def status(self):
#         if self.is_on:
#             print (f"{self.name}: on")
#         else:
#             print (f"{self.name} off")

# class SmartTV (Device):
#     def __init__(self, name, is_on,channel):
#         super().__init__(name, is_on)
#         self.channel = channel
#     def status(self):
#         if self.is_on:
#             print (f"{self.name}: on, watching channel {self.channel}")
#         else:
#             print (f"{self.name}: off")
# class SmartSpeaker (Device):
#     def __init__(self, name, is_on,song):
#         super().__init__(name, is_on)
#         self.song = song
#     def status (self):
#         if self.is_on:
#             print (f"{self.name}: on, and playing {self.song}")
#         else:
#             print (f"{self.name}: off")
# tv = SmartTV("TV",True,14)
# tv.status()
# spk = SmartSpeaker("speaker",False,"kadish")
# spk.status()

# # question 4
# class Device:
#     def __init__(self,name):
#         self.name = name
#     def activate(self):
#         print (f"Activating {self.name} Device")

# class SmartTV (Device):
#     def __init__(self, name):
#         super().__init__(name)
#     def activate(self):
#         print (f"{self.name} is playing on the home screen")

# class SmartLamp (Device):
#     def __init__(self, name):
#         super().__init__(name)

#     def activate(self):
#         print (f"{self.name} is glowing warmly")

# class SmartSpeaker(Device):
#     def __init__(self, name):
#         super().__init__(name)
#     def activate(self):
#         print (f"speaker {self.name} is ready to play music")

# device_list = [SmartTV("yaakov"),SmartLamp("Chu"),SmartSpeaker("woho")]
# for device in device_list:
#     device.activate()


# # question 5
# class Device:
#     def __init__(self,name):
#         self.name = name

#     def set_volume (self, level):
#         print (f"Device {self.name} volume set to {level}")

# class SmartSpeaker(Device):
#     def __init__(self, name):
#         super().__init__(name)

#     def set_volume (self, level):
#         print (f"Speaker {self.name} is now at volume {level}/10")

# class SmartTV(Device):
#     def __init__(self, name):
#         super().__init__(name)
    
#     def set_volume (self, level):
#         if level > 0:
#             print (f"TV: {self.name} | volume: {level}")
#         elif level ==0:
#             print ("Muted")
# smtsp = SmartSpeaker("Bose")
# smtsp.set_volume(9)
# smtsp.set_volume(3)
        
# # question 6
# class Device:
#     def __init__(self, name):
#         self.name =name
#     def run_command (self,cmd):
#         print (f"Device {self.name} received command: {cmd}.")

# class SmartSpeaker(Device):
#     def __init__(self, name):
#         super().__init__(name)
#     def run_command (self,cmd):
#         print (f"Smart Speaker {self.name} running {cmd}")
# class SmartTV(Device):
#     def __init__(self, name):
#         super().__init__(name)

#     def run_command (self,cmd):
#         print (f"Smart TV {self.name} running {cmd}")

# class SmartLamp (Device):
#     def __init__(self, name):
#         super().__init__(name)
#     def run_command (self,cmd):
#         print (f"Smart Lamp {self.name} running {cmd}")


# class SmartAC (Device):
#     def __init__(self, name):
#         super().__init__(name)

#     def run_command (self,cmd):
#         print (f"Smart AC {self.name} running {cmd}")

# device_list = [SmartAC("AC"),SmartLamp("Lamp"),SmartSpeaker("Speaker"),SmartTV("TV")]

# def send_command (device,cmd):
#     device.run_command(cmd)

# for device in device_list:
#     send_command(device,"Start")

# question 7
# class Device:
#     def __init__(self,name):
#         self.name = name
#     def run_schedule (self, hour):
#         print (f"{self.name} is idle")

# class SmartTV(Device):
#     def __init__(self, name):
#         super().__init__(name)

#     def run_schedule (self, hour):
#         if 20<= hour <= 23:
#             print (f"{self.name} TV turning on")
#         else:
#             print (f"{self.name} TV turning off")

# class SmartAC (Device):
#     def __init__(self, name):
#         super().__init__(name)

#     def run_schedule (self, hour):
#         if 12 <= hour <= 20:
#             print (f"{self.name} AC turning on")
#         else:
#             print (f"{self.name} AC turning off")

# class SmartLamp (Device):
#     def __init__(self, name):
#         super().__init__(name)

#     def run_schedule (self, hour):
#         if 18 <= hour <= 23:
#             print (f"{self.name} Lamp turning on")
#         else:
#             print (f"{self.name} Lamp turning off")

# device_list = [SmartAC("Living Room"),SmartLamp("Bedroom"),SmartTV("Samsung")]
# for device in device_list:
#     device.run_schedule(21)

        
# # question 8 
# class Dedvice:
#     def __init__(self,name):
#         self.name = name
#     def energy_usage (self):
#         return 10

# class SmartTV (Dedvice):
#     def __init__(self, name):
#         super().__init__(name)

#     def energy_usage (self):
#         return 150

# class SmartAC (Dedvice):
#     def __init__(self, name):
#         super().__init__(name)

#     def energy_usage (self):
#         return 900

# class SmartLamp (Dedvice):
#     def __init__(self, name):
# #         super().__init__(name)

# #     def energy_usage (self):
# #         return 8

# # class SmartSpeaker (Dedvice):
# #     def __init__(self, name):
# #         super().__init__(name)

# #     def energy_usage (self):
# #         return 30

# # device_list = [SmartAC("Living Room"),SmartLamp("Bedroom"),SmartTV("Samsung"),SmartSpeaker("Bose")]
# # sum_watts = 0
# # for device in device_list:
# #     sum_watts += device.energy_usage()
# #     print (f"{device.__class__.__name__}: {device.energy_usage()}W")
# # print (f"Total: {sum_watts}W")

# # question 9 
# class Device:
#     def __init__(self,name):
#         self.name = name
#     def activate():
#         pass
#     def deactivate():
#         pass
#     def status():
#         pass

# class SmartTV (Device):
#     def __init__(self, name):
#         super().__init__(name)

#     def activate(self):
#         print (f"Smart TV {self.name} activated")
#     def deactivate(self):
#         print (f"Smart TV {self.name} de-activated")
#     def status(self):
#         print (f"status report on {self.name} needs updating")
  
        
# class SmartAC (Device):
#     def __init__(self, name):
#         super().__init__(name)

#     def activate(self):
#         print (f"Smart AC {self.name} activated")
#     def deactivate(self):
#         print (f"Smart AC {self.name} de-activated")
#     def status(self):
#         print (f"status report on {self.name} needs updating")
  

# class SmartLamp (Device):
#     def __init__(self, name):
#         super().__init__(name)


#     def activate(self):
#         print (f"Smart Lamp {self.name} activated")
#     def deactivate(self):
#         print (f"Smart LAmp {self.name} de-activated")
#     def status(self):
#         print (f"status report on {self.name} needs updating")
  
# class SmartSpeaker (Device):
#     def __init__(self, name):
#         super().__init__(name)

#     def activate(self):
#         print (f"Smart Speaker {self.name} activated")
#     def deactivate(self):
#         print (f"Smart Speaker {self.name} de-activated")
#     def status(self):
#         print (f"status report on {self.name} needs updating")
  

# class SmartPhone (Device):
#     def __init__(self, name):
#         super().__init__(name)

#     def activate(self):
#         print (f"Smart Phone {self.name} activated")
#     def deactivate(self):
#         print (f"Smart Phone {self.name} de-activated")
#     def status(self):
#         print (f"status report on {self.name} needs updating")
  
# class HomeSystem:
#     device_list = []

#     def activate_all (device_list):
#         for device in device_list:
#             device.activate()
    
#     def deactivate_all (device_list):
#         for device in device_list:
#             device.deactivate()

#     def system_report (device_list):
#         for device in device_list:
#             device.status()

# d_list = [SmartAC("Living Room"),SmartLamp("Bedroom"),SmartTV("Samsung"),SmartSpeaker("Bose"), SmartPhone("Apple")]
# for device in d_list:
#     HomeSystem.device_list.append(device)

# HomeSystem.activate_all(HomeSystem.device_list) 
# HomeSystem.deactivate_all(HomeSystem.device_list)
# HomeSystem.system_report(HomeSystem.device_list)

# question 10
class Device:
    def __init__(self, name):
        self.name = name
    def trigger_alarm (self, alert_type):
        print (f"{self.name} received alert: {alert_type}")

class SmartSpeaker (Device):
    def __init__(self, name):
        super().__init__(name)

    def trigger_alarm (self, alarm_message):
        print (f"{self.name} alarm sound message is: {alarm_message}")

class SmartLamp (Device):
    def __init__(self, name):
        super().__init__(name)
        

    def trigger_alarm (self, trigger):
        print (f"{self.name} {trigger} trigger recieved, flash is now on")


class SmartTV (Device):
    def __init__(self, name):
        super().__init__(name)

    def trigger_alarm (self, emergency_broadcast):
        print (f"{self.name} is showing this emergency broafcast message: alert: {emergency_broadcast}")


class DoorLock (Device):
    def __init__(self, name):
        super().__init__(name)
        self.is_locked = False

    def trigger_alarm (self, trigger):
        self.is_locked = True
        print (f"There is a {trigger} trigger. Door is now Locked")

class Alarmsystem:
    devices = [DoorLock("My Door"),SmartTV("My TV"),SmartLamp("My Lamp"),SmartSpeaker("My speaker")]

    def send_alert(alert_type):
        for device in Alarmsystem.devices:
            device.trigger_alarm(alert_type)

Alarmsystem.send_alert("fire")


