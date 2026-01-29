"""
Unit tests untuk QR Code Generator
"""
import unittest
import os
from unittest.mock import patch, MagicMock
from src.games.qr_generator import generate_qr_code


class TestQRGenerator(unittest.TestCase):
    """Test cases untuk QR code generator."""

    @patch('builtins.input', side_effect=['https://google.com', 'test_qr.png', 'n'])
    @patch('qrcode.QRCode')
    def test_generate_qr_code(self, mock_qr_class, mock_input):
        """Test generating QR code."""
        # Mock QRCode instance
        mock_qr = MagicMock()
        mock_qr_class.return_value = mock_qr
        mock_image = MagicMock()
        mock_qr.make_image.return_value = mock_image

        try:
            generate_qr_code()
            # Verify methods were called
            mock_qr.add_data.assert_called_once_with('https://google.com')
            mock_qr.make_image.assert_called_once()
            mock_image.save.assert_called_once_with('test_qr.png')
        except Exception as e:
            self.fail(f"generate_qr_code() raised {e}")

    @patch('builtins.input', side_effect=['', 'https://google.com', 'qrcode.png', 'n'])
    @patch('qrcode.QRCode')
    def test_empty_data_handling(self, mock_qr_class, mock_input):
        """Test handling empty data input."""
        mock_qr = MagicMock()
        mock_qr_class.return_value = mock_qr
        mock_image = MagicMock()
        mock_qr.make_image.return_value = mock_image

        try:
            generate_qr_code()
        except Exception as e:
            self.fail(f"generate_qr_code() raised {e}")

    @patch('builtins.input', side_effect=['Hello World', '', 'n'])
    @patch('qrcode.QRCode')
    def test_default_filename(self, mock_qr_class, mock_input):
        """Test default filename when empty."""
        mock_qr = MagicMock()
        mock_qr_class.return_value = mock_qr
        mock_image = MagicMock()
        mock_qr.make_image.return_value = mock_image

        try:
            generate_qr_code()
            # Verify default filename was used
            mock_image.save.assert_called_once_with('qrcode.png')
        except Exception as e:
            self.fail(f"generate_qr_code() raised {e}")

    @patch('builtins.input', side_effect=['Test', 'qr1.png', 'y', 'Test2', 'qr2.png', 'n'])
    @patch('qrcode.QRCode')
    def test_multiple_qr_generation(self, mock_qr_class, mock_input):
        """Test generating multiple QR codes."""
        mock_qr = MagicMock()
        mock_qr_class.return_value = mock_qr
        mock_image = MagicMock()
        mock_qr.make_image.return_value = mock_image

        try:
            generate_qr_code()
            # Verify multiple calls
            self.assertEqual(mock_qr.add_data.call_count, 2)
        except Exception as e:
            self.fail(f"generate_qr_code() raised {e}")


if __name__ == '__main__':
    unittest.main()
