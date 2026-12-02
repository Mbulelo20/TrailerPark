from django.test import TestCase
from unittest.mock import patch


class BrowseViewTests(TestCase):
    @patch("base.views.api.discover_movies")
    def test_browse_handles_fewer_than_ten_results(self, discover_movies):
        discover_movies.return_value = {
            "results": [{"backdrop_path": "/one.jpg"}]
        }

        response = self.client.get("/browse")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["img"], "/one.jpg")

    @patch("base.views.api.discover_movies")
    def test_browse_handles_no_results(self, discover_movies):
        discover_movies.return_value = {"results": []}

        response = self.client.get("/browse")

        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.context["img"])

    @patch("base.views.api.discover_movies")
    def test_browse_paginates_results(self, discover_movies):
        discover_movies.return_value = {
            "results": [{"backdrop_path": "/two.jpg"}],
            "total_pages": 4,
        }

        response = self.client.get("/browse?page=2")

        self.assertEqual(response.status_code, 200)
        discover_movies.assert_called_once_with(page=2)
        self.assertEqual(response.context["current_page"], 2)
        self.assertContains(response, '?page=1')
        self.assertContains(response, '?page=3')


class SearchViewTests(TestCase):
    @patch("base.views.api.search")
    def test_no_results_keeps_search_term(self, search):
        search.return_value = {"results": []}

        response = self.client.post(
            "/search/",
            {"movie_name": "A movie that does not exist"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No matches found.")
        self.assertContains(response, "A movie that does not exist")
