import unittest
from app import *

class ProjectTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(run({'idempotent':True,'events':['timeout','success']})[0]['delay_seconds'],1)
    def test_case_2(self):
        self.assertEqual(run({'events':['timeout']})[0]['action'],'stop_failure')
    def test_non_boolean_idempotency_fails_closed(self):
        for value in ('false', 'true', 1, [], None, {'approved': True}):
            with self.subTest(value=value):
                self.assertEqual(run({'idempotent':value,'events':['timeout','success']}), [{'attempt':1,'action':'stop_failure'}])
    def test_explicit_false_stops(self):
        self.assertEqual(run({'idempotent':False,'events':['transient','success']}), [{'attempt':1,'action':'stop_failure'}])
