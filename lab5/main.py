from proxy import VideoProxy
from adapter import CelsiusSensor, FahrenheitSensor, SensorAdapter
from bridge import TV, Radio, Remote, AdvancedRemote


def showTemperature(sensor):
    print(f"Температура: {sensor.getCelsius()} C")


def main():
    print("1. Proxy")
    video = VideoProxy("movie.mp4")
    video.play()
    video.play()

    print("\n2. Adapter")
    showTemperature(CelsiusSensor(22.5))
    showTemperature(SensorAdapter(FahrenheitSensor(77)))

    print("\n3. Bridge")
    tv = TV()
    remote = Remote(tv)
    remote.powerOn()
    remote.volumeUp()
    print(tv.getStatus())

    AdvancedRemote(tv).mute()
    print(tv.getStatus())

    radio = Radio()
    radioRemote = AdvancedRemote(radio)
    radioRemote.powerOn()
    radioRemote.volumeDown()
    print(radio.getStatus())


if __name__ == "__main__":
    main()
