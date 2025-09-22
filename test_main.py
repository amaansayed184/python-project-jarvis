import os
import time
import unittest
from unittest.mock import patch, MagicMock
# Since pyttsx3 is initialized at the global level in main.py, we need to patch it before importing the function
with patch('pyttsx3.init') as mock_init:
    from main import screenshot

class TestScreenshot(unittest.TestCase):
    @patch('pyautogui.screenshot')
    @patch('main.tt')
    def test_screenshot_saves_to_desktop(self, mock_time, mock_screenshot):
        # Arrange
        timestamp = time.time()
        mock_time.time.return_value = timestamp
        desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
        expected_filename = os.path.join(desktop_path, f"{timestamp}.png")

        # Mock the image object and its show method
        mock_img = MagicMock()
        mock_screenshot.return_value = mock_img

        # Act
        screenshot()

        # Assert
        mock_screenshot.assert_called_once_with(expected_filename)
        mock_img.show.assert_called_once()

        # Clean up the created file for a real run (if we weren't mocking)
        if os.path.exists(expected_filename):
            os.remove(expected_filename)

if __name__ == '__main__':
    unittest.main()
