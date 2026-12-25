# test_magentaloop.py
"""
Tests for MagentaLoop module.
"""

import unittest
from magentaloop import MagentaLoop

class TestMagentaLoop(unittest.TestCase):
    """Test cases for MagentaLoop class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = MagentaLoop()
        self.assertIsInstance(instance, MagentaLoop)
        
    def test_run_method(self):
        """Test the run method."""
        instance = MagentaLoop()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
