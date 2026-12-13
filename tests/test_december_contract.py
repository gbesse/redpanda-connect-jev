import unittest
from processor import enrich_batch
import json

class Contract(unittest.TestCase):
    def test_batch_total_budget_precedes_the_first_evaluation(self):
        raw=json.dumps({"text":"test","padding":"a"*90000})
        def forbidden(*args): self.fail("provider called")
        with self.assertRaisesRegex(ValueError,"Batch too large"):
            enrich_batch([raw]*23,evaluate=forbidden,api_key="fixture")
