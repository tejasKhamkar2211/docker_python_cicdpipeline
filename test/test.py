
import unittest
from app import app

class TestApp(unittest.TestCase):

    def setUp(self):
        self.tester = app.test_client()

    def test_home(self):
        response = self.tester.get('/')

        # Check HTTP response
        self.assertEqual(response.status_code, 200)

        # Check HTML response
        self.assertIn(b'<html>', response.data)

        # Check page title
        self.assertIn(
            b'Kal Sarava Chintani - Dnyaneshwar Maharaj Palkhi Sohala',
            response.data
        )

        # Check main heading
        self.assertIn(
            b'Paule Chalati Pandharichi Vari',
            response.data
        )

        # Check HTML content type
        self.assertIn(
            'text/html',
            response.content_type
        )

if __name__ == "__main__":
    unittest.main()
