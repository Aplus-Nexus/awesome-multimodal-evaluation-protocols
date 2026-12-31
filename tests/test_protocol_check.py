import copy
import unittest
from pathlib import Path
from tools.protocol_check import ROOT, compare, load, validate_record, validate_catalog

class TestProtocol(unittest.TestCase):
    def setUp(self):
        self.a = load(ROOT/'examples/video-v2-a.json')
    def test_catalog(self):
        self.assertEqual(validate_catalog(), {'families': 3, 'variants': 6, 'status': 'passed'})
    def test_mismatch(self):
        result=compare(self.a, load(ROOT/'examples/video-v2-b.json'))
        self.assertEqual(result['status'],'not-protocol-matched')
        self.assertEqual({x['field'] for x in result['different_protocol_fields']}, {'metric','aggregation','modality'})
    def test_missing(self):
        result=compare(self.a, load(ROOT/'examples/video-v2-missing.json'))
        self.assertEqual(result['status'],'insufficient-metadata')
        self.assertEqual([x['field'] for x in result['unknown_fields']], ['parser'])
    def test_model_comparison(self):
        result=compare(self.a, load(ROOT/'examples/video-v2-matched.json'))
        self.assertEqual(result['status'],'protocol-matched-as-recorded')
        self.assertTrue(result['different_models'])
    def test_unknown_model(self):
        self.assertEqual(compare(self.a,{**self.a,'model_revision':None})['status'],'insufficient-metadata')
    def test_missing_key_is_error(self):
        b=copy.deepcopy(self.a); del b['sample_set']
        with self.assertRaises(ValueError): validate_record(b)
    def test_invalid_unit(self):
        with self.assertRaises(ValueError): validate_record({**self.a,'unit':'unknown'})
    def test_mme_pairing_required(self):
        b={**self.a,'benchmark':'mme'}
        with self.assertRaises(ValueError): validate_record(b)
    def test_known_mismatch_with_unknown(self):
        b={**self.a,'edition':'v1','parser':None}
        result=compare(self.a,b)
        self.assertEqual(result['status'],'not-protocol-matched')
        self.assertTrue(result['unknown_fields'])
    def test_empty_string_is_error(self):
        with self.assertRaises(ValueError): validate_record({**self.a,'parser':' '})

if __name__=='__main__': unittest.main()
