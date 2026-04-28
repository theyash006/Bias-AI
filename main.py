from __future__ import annotations

import sys


def _missing_dependency_message(error: ModuleNotFoundError) -> int:
    package = error.name or "unknown-package"
    print(
        "\nFAIRMIND AI could not start because a required dependency is missing.\n"
        f"Missing module: {package}\n\n"
        "Install the desktop dependencies with:\n"
        "pip install -r requirements.txt\n"
    )
    return 1


def main() -> int:
    try:
        from PyQt5.QtCore import Qt
        from PyQt5.QtGui import QIcon
        from PyQt5.QtWidgets import QApplication

        from modules.storage import APP_NAME, AppStorage
        from ui.main_window import LoginWindow, MainWindow, SplashScreen, default_logo_pixmap
    except ModuleNotFoundError as error:
        return _missing_dependency_message(error)

    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setWindowIcon(QIcon(default_logo_pixmap(128)))
    app.setStyle("Fusion")

    storage = AppStorage()
    settings = storage.load_settings()

    splash = SplashScreen()
    login = LoginWindow(storage, settings)
    windows: dict[str, MainWindow] = {}

    def open_main() -> None:
        main_window = MainWindow(storage, settings)
        windows["main"] = main_window
        main_window.show()

    splash.finished.connect(lambda: (splash.close(), login.show()))
    login.login_successful.connect(open_main)
    splash.show()
    return app.exec_()


if __name__ == "__main__":
    raise SystemExit(main())
