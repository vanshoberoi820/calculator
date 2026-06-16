import unittest
import json
from app import app

class CalculatorTestCase(unittest.TestCase):
    def setUp(self):
        # Create a test client for the Flask app
        self.app = app.test_client()
        self.app.testing = True

    def test_addition(self):
        response = self.app.post('/calculate', 
                                 data=json.dumps({'num1': '10', 'num2': '5', 'operator': '+'}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['result'], 15)

    def test_subtraction(self):
        response = self.app.post('/calculate', 
                                 data=json.dumps({'num1': '10', 'num2': '5', 'operator': '-'}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['result'], 5)

    def test_multiplication(self):
        response = self.app.post('/calculate', 
                                 data=json.dumps({'num1': '10', 'num2': '5', 'operator': '*'}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['result'], 50)

    def test_division(self):
        response = self.app.post('/calculate', 
                                 data=json.dumps({'num1': '10', 'num2': '2', 'operator': '/'}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['result'], 5)

    def test_divide_by_zero(self):
        response = self.app.post('/calculate', 
                                 data=json.dumps({'num1': '10', 'num2': '0', 'operator': '/'}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 400)
        self.assertIn('Cannot divide by zero', data['error'])

    def test_invalid_input(self):
        response = self.app.post('/calculate', 
                                 data=json.dumps({'num1': 'abc', 'num2': '5', 'operator': '+'}),
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 400)
        self.assertIn('Invalid input', data['error'])

if __name__ == '__main__':
    unittest.main()
