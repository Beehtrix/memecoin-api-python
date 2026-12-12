import io
import json
import os
import unittest
from unittest import mock

import memecoin_api
from memecoin_api import MemecoinAPI, MemecoinAPIError

MINT = "8o9YbJHdhhpJgyPoWDRZBqvJkKCiKZYuVkW6Qpccpump"


class FakeResp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


class Tests(unittest.TestCase):
    def setUp(self):
        self.api = MemecoinAPI(key="c2a_test")

    def test_every_endpoint(self):
        n = len([m for m in dir(self.api.memecoin) if not m.startswith("_")]) + len([m for m in dir(self.api.crypto) if not m.startswith("_")])
        self.assertEqual(n, 88)

    def test_get(self):
        with mock.patch("urllib.request.urlopen", return_value=FakeResp(json.dumps({"data": {"ok": 1}}).encode())) as u:
            self.assertEqual(self.api.memecoin.first_buyers(MINT, limit=5), {"ok": 1})
            req = u.call_args[0][0]
            self.assertEqual(req.full_url, "https://api.memecoinapi.com/v1/memecoin/token/%s/first-buyers?limit=5" % MINT)
            self.assertEqual(req.get_header("Authorization"), "Bearer c2a_test")

    def test_post(self):
        with mock.patch("urllib.request.urlopen", return_value=FakeResp(b'{"data": {}}')) as u:
            self.api.memecoin.prices(mints=[MINT])
            req = u.call_args[0][0]
            self.assertEqual(req.get_method(), "POST")
            self.assertEqual(json.loads(req.data), {"mints": [MINT]})

    def test_missing_key(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(MemecoinAPIError) as c:
                MemecoinAPI().memecoin.trending()
            self.assertEqual(c.exception.code, "missing_api_key")


if __name__ == "__main__":
    unittest.main()
