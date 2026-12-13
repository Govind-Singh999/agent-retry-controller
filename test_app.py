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

    def test_nonfinite_retry_policy_rejected(self):
        for field in ('base_seconds', 'cap_seconds'):
            for value in (float('nan'), float('inf'), float('-inf'), 'nan', 'inf', '-inf'):
                with self.subTest(field=field, value=value):
                    with self.assertRaises(ValueError):
                        run({'idempotent': True, 'events': ['timeout', 'success'], field: value})
    def test_finite_retry_policy_boundaries(self):
        for policy, expected in (({}, 1), ({'base_seconds': 0}, 0), ({'cap_seconds': 0.5}, 0.5)):
            with self.subTest(policy=policy):
                self.assertEqual(run({'idempotent': True, 'events': ['timeout', 'success'], **policy})[0]['delay_seconds'], expected)
