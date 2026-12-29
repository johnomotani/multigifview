import unittest
from unittest.mock import patch

from multigifview import __main__ as viewer


class FileDialogTests(unittest.TestCase):
    def run_viewer(self, args, selection):
        with patch.object(viewer, "QApplication") as application, patch.object(
            viewer, "QFileDialog", create=True
        ) as dialog, patch.object(viewer, "MultiGifView") as window, patch(
            "multigifview.__version__", "test", create=True
        ), patch("signal.signal"), patch("sys.argv", ["multigifview"] + args):
            application.return_value.exec_.return_value = 0
            dialog.getOpenFileNames.return_value = (selection, "GIF files (*.gif *.GIF)")
            with self.assertRaises(SystemExit) as exit_status:
                viewer.main()
            self.assertEqual(exit_status.exception.code, 0)
            return application.return_value, dialog, window

    def test_choose_multiple_files_with_options(self):
        files = ["my film.gif", "other.GIF"]
        app, dialog, window = self.run_viewer(["-n", "-c", "3", "-s", "2", "-z", "75"], files)
        dialog.getOpenFileNames.assert_called_once()
        window.assert_called_once_with(
            tuple(files), max_columns=3, titles=False, step=2, initial_zoom=75.0
        )
        window.return_value.show.assert_called_once_with()
        app.exec_.assert_called_once_with()

    def test_cancel_exits_without_starting_event_loop(self):
        app, dialog, window = self.run_viewer([], [])
        dialog.getOpenFileNames.assert_called_once()
        window.assert_not_called()
        app.exec_.assert_not_called()

    def test_explicit_files_skip_dialog(self):
        app, dialog, window = self.run_viewer(["one.gif"], [])
        dialog.getOpenFileNames.assert_not_called()
        window.assert_called_once_with(
            ("one.gif",), max_columns=2, titles=True, step=1, initial_zoom=None
        )
        app.exec_.assert_called_once_with()
