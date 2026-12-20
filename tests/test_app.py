import unittest
from app import response
class AppTest(unittest.TestCase):
    def test_health(self): self.assertEqual(response("/healthz"),(200,{"status":"ok"}))
    def test_ready(self): self.assertEqual(response("/readyz")[0],200)
    def test_home(self): self.assertEqual(response("/")[1]["service"],"cloud-native-service-lab")
    def test_missing(self): self.assertEqual(response("/unknown")[0],404)
