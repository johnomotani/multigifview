import unittest
from unittest.mock import patch

from multigifview import __main__ as viewer


class PlaybackTest(unittest.TestCase):
    def test_starts_paused_by_default(self):
        with patch.object(viewer, "QApplication"), patch.object(
            viewer, "MultiGifView"
        ) as window:
            viewer.show_gifs("one.gif")
            window.return_value.play_action.assert_not_called()

    def test_starts_playback_once_for_multiple_gifs(self):
        with patch.object(viewer, "QApplication"), patch.object(
            viewer, "MultiGifView"
        ) as window:
            viewer.show_gifs("one.gif", "two.gif", autoplay=True)
            window.return_value.play_action.assert_called_once_with()

    @patch("multigifview.__version__", "test", create=True)
    @patch("signal.signal")
    @patch.object(viewer, "show_gifs", return_value=0)
    def test_command_line_autoplay(self, show, _signal):
        for args in ([], ["-a"], ["--autoplay"]):
            with self.subTest(args=args), patch(
                "sys.argv", ["multigifview", *args, "one.gif"]
            ):
                with self.assertRaises(SystemExit) as exit_code:
                    viewer.main()
                self.assertEqual(exit_code.exception.code, 0)
                self.assertEqual(show.call_args[1]["autoplay"], bool(args))
