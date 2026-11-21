from django.test import SimpleTestCase
from django.urls import reverse


class HomePageTests(SimpleTestCase):
    def test_home_url_renders_the_index_and_base_templates(self):
        self.assertEqual(reverse("index"), "/")
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "index.html")
        self.assertTemplateUsed(response, "base.html")

    def test_home_page_identifies_the_portal(self):
        response = self.client.get(reverse("index"))
        self.assertContains(response, "<title>Online Job Portal</title>", html=True)
        self.assertContains(response, "<h1>Online Job Portal</h1>", html=True)
