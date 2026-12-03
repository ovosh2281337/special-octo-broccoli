class Video:
    def play(self):
        raise NotImplementedError


class RealVideo(Video):
    def __init__(self, filename):
        self.filename = filename
        self.loadFromDisk()

    def loadFromDisk(self):
        print("Загрузка видео:", self.filename)

    def play(self):
        print("Воспроизведение видео:", self.filename)


class VideoProxy(Video):
    def __init__(self, filename):
        self.filename = filename
        self.realVideo = None

    def play(self):
        if self.realVideo is None:
            self.realVideo = RealVideo(self.filename)
        self.realVideo.play()
