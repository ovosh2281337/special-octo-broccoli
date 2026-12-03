class TemperatureSensor:
    def getCelsius(self):
        raise NotImplementedError


class CelsiusSensor(TemperatureSensor):
    def __init__(self, tempC):
        self.tempC = tempC

    def getCelsius(self):
        return self.tempC


class FahrenheitSensor:
    def __init__(self, tempF):
        self.tempF = tempF

    def getFahrenheit(self):
        return self.tempF


class SensorAdapter(TemperatureSensor):
    def __init__(self, sensor):
        self.sensor = sensor

    def getCelsius(self):
        tempF = self.sensor.getFahrenheit()
        return round((tempF - 32) * 5 / 9, 1)
