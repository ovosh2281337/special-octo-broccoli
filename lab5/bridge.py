class Appliance:
    def __init__(self):
        self.isOn = False
        self.volume = 30

    def turnOn(self):
        self.isOn = True

    def turnOff(self):
        self.isOn = False

    def setVolume(self, value):
        self.volume = max(0, min(100, value))

    def getVolume(self):
        return self.volume

    def getStatus(self):
        raise NotImplementedError


class TV(Appliance):
    def getStatus(self):
        state = "вкл" if self.isOn else "выкл"
        return f"Телевизор: {state}, громкость {self.volume}"


class Radio(Appliance):
    def getStatus(self):
        state = "вкл" if self.isOn else "выкл"
        return f"Радио: {state}, громкость {self.volume}"


class Remote:
    def __init__(self, appliance):
        self.appliance = appliance

    def powerOn(self):
        self.appliance.turnOn()

    def powerOff(self):
        self.appliance.turnOff()

    def volumeUp(self):
        self.appliance.setVolume(self.appliance.getVolume() + 10)

    def volumeDown(self):
        self.appliance.setVolume(self.appliance.getVolume() - 10)


class AdvancedRemote(Remote):
    def mute(self):
        self.appliance.setVolume(0)
