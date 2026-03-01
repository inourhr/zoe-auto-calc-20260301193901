"""Programmer calculator supporting hex/bin/oct/dec formats and bitwise operations."""


class Calculator:
    """A programmer calculator for various number formats and operations."""
    
    @staticmethod
    def parse(value):
        """
        Parse a number from string in various formats.
        
        Supports:
        - Hexadecimal: 0x prefix (e.g., '0xFF', '0x10')
        - Binary: 0b prefix (e.g., '0b1010', '0b11')
        - Octal: 0o prefix (e.g., '0o17', '0o755')
        - Decimal: no prefix (e.g., '42', '100')
        
        Args:
            value: String representation or integer
            
        Returns:
            Integer value
            
        Raises:
            ValueError: If the string cannot be parsed
        """
        if isinstance(value, int):
            return value
        
        value = str(value).strip()
        
        try:
            # Python's int() function handles 0x, 0b, 0o prefixes with base=0
            return int(value, 0)
        except ValueError:
            raise ValueError(f"Cannot parse value: {value}")
    
    @staticmethod
    def add(a, b):
        """Add two numbers."""
        return Calculator.parse(a) + Calculator.parse(b)
    
    @staticmethod
    def sub(a, b):
        """Subtract b from a."""
        return Calculator.parse(a) - Calculator.parse(b)
    
    @staticmethod
    def and_(a, b):
        """Bitwise AND operation."""
        return Calculator.parse(a) & Calculator.parse(b)
    
    @staticmethod
    def or_(a, b):
        """Bitwise OR operation."""
        return Calculator.parse(a) | Calculator.parse(b)
    
    @staticmethod
    def xor(a, b):
        """Bitwise XOR operation."""
        return Calculator.parse(a) ^ Calculator.parse(b)
    
    @staticmethod
    def not_(a, bits=32):
        """
        Bitwise NOT operation.
        
        Args:
            a: The value to negate
            bits: Number of bits for the result (default: 32)
            
        Returns:
            Bitwise NOT within the specified bit width
        """
        value = Calculator.parse(a)
        # Create a mask for the specified bit width
        mask = (1 << bits) - 1
        return (~value) & mask
    
    @staticmethod
    def shl(a, shift):
        """Shift left operation."""
        return Calculator.parse(a) << Calculator.parse(shift)
    
    @staticmethod
    def shr(a, shift):
        """Shift right operation (logical shift)."""
        return Calculator.parse(a) >> Calculator.parse(shift)
    
    @staticmethod
    def format_result(value, format_type='dec'):
        """
        Format a number for display.
        
        Args:
            value: Integer value
            format_type: Output format ('hex', 'bin', 'oct', 'dec')
            
        Returns:
            Formatted string
        """
        if format_type == 'hex':
            return hex(value)
        elif format_type == 'bin':
            return bin(value)
        elif format_type == 'oct':
            return oct(value)
        else:
            return str(value)
