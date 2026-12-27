import unittest
from unittest.mock import patch

from Qt.QtGui import QIcon, QPixmap
from Qt.QtWidgets import QApplication

from multigifview.core import MultiGifView


class ButtonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def make_window(self, icon):
        with patch.object(QIcon, "fromTheme", return_value=icon):
            window = MultiGifView(["unused.gif"], max_columns=1, titles=False, step=1)
        self.addCleanup(window.close)
        return window

    def test_controls_are_visible_without_an_icon_theme(self):
        window = self.make_window(QIcon())
        controls = (
            "beginning", "previous", "play", "next", "end", "quit",
            "zoom_out", "zoom_in", "zoom_reset",
        )
        for name in controls:
            with self.subTest(name=name):
                button = getattr(window, name + "_button")
                self.assertTrue(button.text() or not button.icon().isNull())

    def test_existing_icons_are_preserved(self):
        icon = QIcon(QPixmap(16, 16))
        window = self.make_window(icon)
        for button in (window.play_button, window.zoom_in_button):
            self.assertEqual(button.icon().cacheKey(), icon.cacheKey())
            self.assertEqual(button.text(), "")
