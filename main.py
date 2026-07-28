import sys

from PySide6.QtWidgets import QApplication

from ui.main_window import MainWindow


class Application:
    """
    Main Application
    """

    def __init__(self):
        self.app = QApplication(sys.argv)

        self.window = MainWindow()

    def run(self):
        self.window.show()
        sys.exit(self.app.exec())


def main():
    application = Application()
    application.run()


if __name__ == "__main__":
    main()