"""Unit tests for the programmer calculator."""

import unittest
from calculator import Calculator


class TestCalculatorParsing(unittest.TestCase):
    """Test number format parsing."""
    
    def test_parse_decimal(self):
        """Test decimal number parsing."""
        self.assertEqual(Calculator.parse('42'), 42)
        self.assertEqual(Calculator.parse('100'), 100)
        self.assertEqual(Calculator.parse('0'), 0)
    
    def test_parse_hexadecimal(self):
        """Test hexadecimal number parsing."""
        self.assertEqual(Calculator.parse('0xFF'), 255)
        self.assertEqual(Calculator.parse('0x10'), 16)
        self.assertEqual(Calculator.parse('0xA'), 10)
        self.assertEqual(Calculator.parse('0x0'), 0)
    
    def test_parse_binary(self):
        """Test binary number parsing."""
        self.assertEqual(Calculator.parse('0b1010'), 10)
        self.assertEqual(Calculator.parse('0b11'), 3)
        self.assertEqual(Calculator.parse('0b1111'), 15)
        self.assertEqual(Calculator.parse('0b0'), 0)
    
    def test_parse_octal(self):
        """Test octal number parsing."""
        self.assertEqual(Calculator.parse('0o17'), 15)
        self.assertEqual(Calculator.parse('0o755'), 493)
        self.assertEqual(Calculator.parse('0o10'), 8)
        self.assertEqual(Calculator.parse('0o0'), 0)
    
    def test_parse_integer(self):
        """Test parsing already integer values."""
        self.assertEqual(Calculator.parse(42), 42)
        self.assertEqual(Calculator.parse(0), 0)
    
    def test_parse_invalid(self):
        """Test invalid input raises ValueError."""
        with self.assertRaises(ValueError):
            Calculator.parse('invalid')
        with self.assertRaises(ValueError):
            Calculator.parse('0xGG')


class TestCalculatorArithmetic(unittest.TestCase):
    """Test arithmetic operations."""
    
    def test_add_decimal(self):
        """Test addition with decimal numbers."""
        self.assertEqual(Calculator.add(10, 20), 30)
        self.assertEqual(Calculator.add(0, 5), 5)
        self.assertEqual(Calculator.add(100, -50), 50)
    
    def test_add_mixed_formats(self):
        """Test addition with mixed number formats."""
        self.assertEqual(Calculator.add('0x10', 10), 26)  # 16 + 10
        self.assertEqual(Calculator.add('0b1010', '0o12'), 20)  # 10 + 10
        self.assertEqual(Calculator.add('0xFF', 1), 256)  # 255 + 1
    
    def test_sub_decimal(self):
        """Test subtraction with decimal numbers."""
        self.assertEqual(Calculator.sub(20, 10), 10)
        self.assertEqual(Calculator.sub(5, 0), 5)
        self.assertEqual(Calculator.sub(100, 150), -50)
    
    def test_sub_mixed_formats(self):
        """Test subtraction with mixed number formats."""
        self.assertEqual(Calculator.sub('0x20', 10), 22)  # 32 - 10
        self.assertEqual(Calculator.sub('0b1111', '0o7'), 8)  # 15 - 7


class TestCalculatorBitwise(unittest.TestCase):
    """Test bitwise operations."""
    
    def test_and(self):
        """Test bitwise AND operation."""
        self.assertEqual(Calculator.and_(0b1100, 0b1010), 0b1000)  # 12 & 10 = 8
        self.assertEqual(Calculator.and_('0xFF', '0x0F'), 0x0F)  # 255 & 15 = 15
        self.assertEqual(Calculator.and_(15, 7), 7)
    
    def test_or(self):
        """Test bitwise OR operation."""
        self.assertEqual(Calculator.or_(0b1100, 0b1010), 0b1110)  # 12 | 10 = 14
        self.assertEqual(Calculator.or_('0xF0', '0x0F'), 0xFF)  # 240 | 15 = 255
        self.assertEqual(Calculator.or_(8, 4), 12)
    
    def test_xor(self):
        """Test bitwise XOR operation."""
        self.assertEqual(Calculator.xor(0b1100, 0b1010), 0b0110)  # 12 ^ 10 = 6
        self.assertEqual(Calculator.xor('0xFF', '0xFF'), 0)  # 255 ^ 255 = 0
        self.assertEqual(Calculator.xor(15, 7), 8)
    
    def test_not(self):
        """Test bitwise NOT operation."""
        # NOT with 32-bit width (default)
        self.assertEqual(Calculator.not_(0), 0xFFFFFFFF)
        self.assertEqual(Calculator.not_(0xFFFFFFFF), 0)
        
        # NOT with 8-bit width
        self.assertEqual(Calculator.not_(0, bits=8), 0xFF)
        self.assertEqual(Calculator.not_(0xFF, bits=8), 0)
        self.assertEqual(Calculator.not_(0b1010, bits=4), 0b0101)
    
    def test_shl(self):
        """Test shift left operation."""
        self.assertEqual(Calculator.shl(1, 3), 8)  # 1 << 3 = 8
        self.assertEqual(Calculator.shl('0b1010', 2), 0b101000)  # 10 << 2 = 40
        self.assertEqual(Calculator.shl('0x01', 4), 0x10)  # 1 << 4 = 16
    
    def test_shr(self):
        """Test shift right operation."""
        self.assertEqual(Calculator.shr(8, 3), 1)  # 8 >> 3 = 1
        self.assertEqual(Calculator.shr('0b101000', 2), 0b1010)  # 40 >> 2 = 10
        self.assertEqual(Calculator.shr('0x10', 4), 0x01)  # 16 >> 4 = 1


class TestCalculatorFormatting(unittest.TestCase):
    """Test output formatting."""
    
    def test_format_hex(self):
        """Test hexadecimal output formatting."""
        self.assertEqual(Calculator.format_result(255, 'hex'), '0xff')
        self.assertEqual(Calculator.format_result(16, 'hex'), '0x10')
    
    def test_format_bin(self):
        """Test binary output formatting."""
        self.assertEqual(Calculator.format_result(10, 'bin'), '0b1010')
        self.assertEqual(Calculator.format_result(15, 'bin'), '0b1111')
    
    def test_format_oct(self):
        """Test octal output formatting."""
        self.assertEqual(Calculator.format_result(8, 'oct'), '0o10')
        self.assertEqual(Calculator.format_result(493, 'oct'), '0o755')
    
    def test_format_dec(self):
        """Test decimal output formatting."""
        self.assertEqual(Calculator.format_result(42, 'dec'), '42')
        self.assertEqual(Calculator.format_result(100, 'dec'), '100')


if __name__ == '__main__':
    unittest.main()
