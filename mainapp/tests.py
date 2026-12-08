from django.contrib.staticfiles import finders
from django.templatetags.static import static
from django.test import SimpleTestCase, override_settings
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

    def test_home_page_loads_available_bootstrap_files(self):
        response = self.client.get(reverse("index"))
        for asset in ("css/bootstrap.css", "js/bootstrap.js"):
            with self.subTest(asset=asset):
                self.assertIsNotNone(finders.find(asset))
                self.assertContains(response, f'"{static(asset)}"')


class StaffAdminTests(SimpleTestCase):
    def test_staff_link_leads_anonymous_visitors_to_the_admin_login(self):
        home = self.client.get(reverse("index"))
        self.assertContains(home, 'href="/admin/"')

        response = self.client.get("/admin/", follow=True)
        self.assertRedirects(response, f'{reverse("admin:login")}?next=/admin/')
        self.assertTemplateUsed(response, "admin/login.html")

@override_settings(PUBLIC_PREVIEW=True, ROOT_URLCONF="jobportal.preview_urls")
class PublicPreviewTests(SimpleTestCase):
    def test_public_preview_serves_the_homepage_without_staff_routes(self):
        home = self.client.get(reverse("index"))
        self.assertContains(home, "This is a public preview")
        self.assertNotContains(home, 'href="/admin/"')
        self.assertEqual(self.client.get("/admin/").status_code, 404)
        self.assertEqual(self.client.get("/admin/login/").status_code, 404)
