from PySide6.QtCore import Qt
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QFileDialog,
    QMainWindow,
    QMessageBox,
    QStatusBar,
    QToolBar,
)

from ui.video_player import VideoPlayer


class MainWindow(QMainWindow):
    """
    Main Window of AI Video Translator
    """

    def __init__(self):
        super().__init__()

        self.setWindowTitle("AI Video Translator")
        self.resize(1280, 720)

        # Current opened video
        self.current_video = None

        # UI
        self.video_player = VideoPlayer()
        self.setCentralWidget(self.video_player)

        self.create_menu()
        self.create_toolbar()
        self.create_statusbar()

    # --------------------------------------------------
    # Menu
    # --------------------------------------------------

    def create_menu(self):

        menu_bar = self.menuBar()

        file_menu = menu_bar.addMenu("File")
        edit_menu = menu_bar.addMenu("Edit")
        ai_menu = menu_bar.addMenu("AI")
        subtitle_menu = menu_bar.addMenu("Subtitle")
        tools_menu = menu_bar.addMenu("Tools")
        help_menu = menu_bar.addMenu("Help")

        self.open_action = QAction("Open Video", self)
        self.exit_action = QAction("Exit", self)

        file_menu.addAction(self.open_action)
        file_menu.addSeparator()
        file_menu.addAction(self.exit_action)

        self.open_action.triggered.connect(self.open_video)
        self.exit_action.triggered.connect(self.close)

    # --------------------------------------------------
    # Toolbar
    # --------------------------------------------------

    def create_toolbar(self):

        toolbar = QToolBar("Main Toolbar")

        toolbar.setMovable(False)

        self.addToolBar(Qt.TopToolBarArea, toolbar)

        self.play_action = QAction("Play", self)
        self.pause_action = QAction("Pause", self)
        self.stop_action = QAction("Stop", self)

        toolbar.addAction(self.open_action)
        toolbar.addSeparator()

        toolbar.addAction(self.play_action)
        toolbar.addAction(self.pause_action)
        toolbar.addAction(self.stop_action)

        self.play_action.triggered.connect(self.video_player.play)
        self.pause_action.triggered.connect(self.video_player.pause)
        self.stop_action.triggered.connect(self.video_player.stop)

    # --------------------------------------------------
    # Status Bar
    # --------------------------------------------------

    def create_statusbar(self):

        status = QStatusBar()

        self.setStatusBar(status)

        self.statusBar().showMessage("Ready")

    # --------------------------------------------------
    # Open Video
    # --------------------------------------------------

    def open_video(self):

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Video",
            "",
            "Video Files (*.mp4 *.mkv *.avi *.mov *.wmv)"
        )

        if not file_path:
            return

        self.current_video = file_path

        try:

            self.video_player.load_video(file_path)

            self.statusBar().showMessage(f"Opened : {file_path}")

        except Exception as error:

            QMessageBox.critical(
                self,
                "Error",
                str(error)
            )