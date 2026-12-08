import unittest
from scripts.mod import audit_dockerfile
class T(unittest.TestCase):
    def test_audit(self): self.assertEqual(len(audit_dockerfile("FROM python:latest")), 2)
