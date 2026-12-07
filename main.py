#!/usr/bin/env python3
"""MediCore Hospital Management System - application entry point."""
from __future__ import annotations

import sys
from  PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QApplication, QDialog, QMessageBox
from medicore.config import get_settings
from medicore.data.database import Database
from medicore.exceptions import MediCoreError
from medicore.services import HospitalService
from medicore.ui import theme
from medicore.ui.dialogs import LoginDialog
from medicore.ui.main_window import MainWindow


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("MediCore Hospital Management")
    app.setStyle("Fusion")
    font = QFont()
    font.setFamilies(theme.FONT_FAMILIES)
    font.setPixelSize(13)
    app.setFont(font)
    app.setStyleSheet(theme.stylesheet())

    settings = get_settings()
    db = Database(settings)
    try:
        db.connect()
        service = HospitalService.from_database(db, settings)
        service.has_admin()          # fails early if the tables are missing
    except MediCoreError as exc:
        QMessageBox.critical(None, "Cannot start MediCore",
                             f"{exc}\n\nCheck your .env settings and run:\n    python setup_db.py --seed")
        return 1

    db_info = f"{settings.db_name} @ {settings.db_host}:{settings.db_port}"
    while True:
        login = LoginDialog(service)
        if login.exec() != QDialog.DialogCode.Accepted:
            break
        try:
            service.load_all()
        except MediCoreError as exc:
            QMessageBox.critical(None, "Database error", str(exc))
            break
        window = MainWindow(service, login.admin, db_info)
        window.show()
        app.exec()
        if not window.signed_out:
            break
    db.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
