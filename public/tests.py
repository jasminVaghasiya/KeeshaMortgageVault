from django.test import SimpleTestCase
from django.urls import resolve, reverse


class ProjectSmokeTests(SimpleTestCase):
    def test_public_home_renders_shared_template(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')
        self.assertContains(response, 'Keesha Mortgage Vault')

    def test_feature_app_home_routes_are_registered(self):
        routes = (
            ('accounts_home', '/accounts/'),
            ('mortgages_home', '/mortgages/'),
            ('consultations_home', '/consultations/'),
            ('documents_home', '/documents/'),
            ('enquiries_home', '/enquiries/'),
            ('dashboard_home', '/dashboard/'),
        )

        for route_name, path in routes:
            with self.subTest(path=path):
                self.assertEqual(reverse(route_name), path)
                self.assertEqual(resolve(path).url_name, route_name)
