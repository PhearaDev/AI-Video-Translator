from PySide6.QtCore import QUrl
from PySide6.QtMultimedia import QAudioOutput, QMediaPlayer
from PySide6.QtMultimediaWidgets import QVideoWidget
from PySide6.QtWidgets import QSizePolicy, QVBoxLayout, QWidget


class VideoPlayer(QWidget):
    """
    Video Player Widget
    """

    def __init__(self):
        super().__init__()

        # ---------- Multimedia ----------
        self.player = QMediaPlayer(self)

        self.audio = QAudioOutput(self)
        self.audio.setVolume(0.80)

        self.player.setAudioOutput(self.audio)

        # ---------- Video Widget ----------
        self.video_widget = QVideoWidget()

        self.video_widget.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )

        self.player.setVideoOutput(self.video_widget)

        # ---------- Layout ----------
        layout = QVBoxLayout()

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        layout.addWidget(self.video_widget)

        self.setLayout(layout)

    # --------------------------------------------------
    # Video
    # --------------------------------------------------

    def load_video(self, file_path):

        self.player.setSource(QUrl.fromLocalFile(file_path))

    # --------------------------------------------------
    # Controls
    # --------------------------------------------------

    def play(self):

        self.player.play()

    def pause(self):

        self.player.pause()

    def stop(self):

        self.player.stop()

    # --------------------------------------------------
    # Audio
    # --------------------------------------------------

    def set_volume(self, value):

        self.audio.setVolume(value / 100)