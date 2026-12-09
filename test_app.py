import unittest
from app import *

class ProjectTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(run({'idempotent':True,'events':['timeout','success']})[0]['delay_seconds'],1)
    def test_case_2(self):
        self.assertEqual(run({'events':['timeout']})[0]['action'],'stop_failure')
