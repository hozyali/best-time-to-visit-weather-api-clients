import io, json, sys, unittest, urllib.error
sys.path.insert(0, ".")
from best_time_to_visit import BestTimeToVisit, BestTimeToVisitError

class FakeResponse(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): self.close()

def mock_opener(capture, body=None, status=200):
    def opener(req):
        capture["url"] = req.full_url
        capture["headers"] = dict(req.header_items())
        payload = json.dumps(body or {"data": {"ok": True}, "meta": {}}).encode()
        if status >= 400:
            raise urllib.error.HTTPError(req.full_url, status, "err", {}, io.BytesIO(payload))
        return FakeResponse(payload)
    return opener

class Client(unittest.TestCase):
    def test_best_time_url_and_headers(self):
        c = {}; api = BestTimeToVisit(api_key="test-key", opener=mock_opener(c))
        self.assertTrue(api.best_time("bali", units="imperial")["data"]["ok"])
        self.assertEqual(c["url"],
          "https://best-time-to-visit-api.p.rapidapi.com/v1/best-time/bali?units=imperial")
        self.assertEqual(c["headers"]["X-rapidapi-key"], "test-key")
        self.assertEqual(c["headers"]["X-rapidapi-host"], "best-time-to-visit-api.p.rapidapi.com")
    def test_compare_and_rankings(self):
        c = {}; api = BestTimeToVisit(api_key="k", opener=mock_opener(c))
        api.compare(["paris", "rome"], "may")
        self.assertIn("/v1/compare?places=paris%2Crome&month=may", c["url"])
        api.rankings(1, region="europe", limit=10)
        self.assertIn("/v1/rankings/1?region=europe&limit=10", c["url"])
    def test_missing_key_and_api_error(self):
        import os; os.environ.pop("RAPIDAPI_KEY", None)
        with self.assertRaises(ValueError): BestTimeToVisit()
        api = BestTimeToVisit(api_key="k", opener=mock_opener(
            {}, {"error": {"status": 404, "message": "unknown place"}}, 404))
        with self.assertRaises(BestTimeToVisitError) as cm: api.climate("nope")
        self.assertEqual(cm.exception.status, 404)
if __name__ == "__main__": unittest.main()
