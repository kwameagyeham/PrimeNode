# test_primenode.py
"""
Tests for PrimeNode module.
"""

import unittest
from primenode import PrimeNode

class TestPrimeNode(unittest.TestCase):
    """Test cases for PrimeNode class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = PrimeNode()
        self.assertIsInstance(instance, PrimeNode)
        
    def test_run_method(self):
        """Test the run method."""
        instance = PrimeNode()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
