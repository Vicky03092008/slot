from django.test import TestCase
from django.templatetags.static import static


class HomePageTests(TestCase):
    def test_home_page_displays_sample_html(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'myapp/home.html')
        self.assertContains(response, f'src="{static("myapp/logo.png")}"')
