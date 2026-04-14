from django.test import SimpleTestCase


class SearchApiTests(SimpleTestCase):
    def test_search_returns_case_insensitive_matches(self):
        response = self.client.get("/api/search/", {"q": "redis"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {
                "query": "redis",
                "count": 1,
                "results": ["Redis Caching"],
            },
        )

    def test_search_requires_query_parameter(self):
        response = self.client.get("/api/search/")

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json(),
            {"error": "Query parameter 'q' is required."},
        )

    def test_search_rejects_non_integer_limit(self):
        response = self.client.get("/api/search/", {"q": "data", "limit": "abc"})

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json(),
            {"error": "Query parameter 'limit' must be an integer."},
        )

    def test_search_rejects_limit_out_of_range(self):
        response = self.client.get("/api/search/", {"q": "data", "limit": 0})

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json(),
            {"error": "Query parameter 'limit' must be between 1 and 50."},
        )

    def test_search_honors_limit(self):
        response = self.client.get("/api/search/", {"q": "i", "limit": 2})

        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["query"], "i")
        self.assertEqual(payload["count"], 2)
        self.assertEqual(len(payload["results"]), 2)
