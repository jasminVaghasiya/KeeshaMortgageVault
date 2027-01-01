from django.test import SimpleTestCase
from django.urls import resolve, reverse


class ProjectSmokeTests(SimpleTestCase):
    def test_public_home_renders_shared_template(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')
        self.assertContains(response, '<a href="/" aria-current="page">Home</a>', html=True)
        self.assertContains(response, 'Keesha Mortgage Vault')
        self.assertContains(response, 'Your Property Dreams Start with the Right Mortgage.')
        self.assertContains(response, 'Your Trusted Partner in <em>Mortgage Guidance</em>')
        self.assertContains(response, 'Residential Mortgage')
        self.assertContains(response, 'Commercial Mortgage')
        self.assertContains(response, 'Buy-to-Let Mortgage')
        self.assertContains(response, 'Remortgage')
        self.assertContains(response, 'Find Mortgage Solutions for Different <em>Property Types</em>')
        self.assertContains(response, 'Residential Houses')
        self.assertContains(response, 'Commercial Buildings')
        self.assertContains(response, 'Investment Properties')
        self.assertContains(response, 'How KMV <em>Works</em>')
        self.assertContains(response, 'Understand Your Mortgage <em>Affordability</em>')
        self.assertContains(response, 'Calculate My Affordability')
        self.assertContains(response, 'Why Choose <em>KMV?</em>')
        self.assertContains(response, 'Support throughout your journey')
        self.assertContains(response, 'Let’s Discuss Your Property Goals.')
        self.assertContains(response, 'Mortgage <em>FAQs</em>')
        self.assertContains(response, 'What is a mortgage?')
        self.assertContains(response, reverse('mortgage_calculator'))

    def test_feature_app_home_routes_are_registered(self):
        routes = (
            ('accounts_home', '/accounts/'),
            ('mortgages_home', '/mortgages/'),
            ('mortgage_calculator', '/mortgages/calculator/'),
            ('consultations_home', '/consultations/'),
            ('documents_home', '/documents/'),
            ('enquiries_home', '/enquiries/'),
            ('dashboard_home', '/dashboard/'),
        )

        for route_name, path in routes:
            with self.subTest(path=path):
                self.assertEqual(reverse(route_name), path)
                self.assertEqual(resolve(path).url_name, route_name)

    def test_mortgage_and_calculator_pages_use_only_the_shared_layout(self):
        options = self.client.get(reverse('mortgages_home'))
        calculator = self.client.get(reverse('mortgage_calculator'))

        self.assertEqual(options.status_code, 200)
        self.assertTemplateUsed(options, 'mortgages/home.html')
        self.assertContains(
            options,
            '<a href="/mortgages/" aria-current="page">Mortgage options</a>',
            html=True,
        )
        self.assertContains(options, 'class="kv-footer" id="contact"')
        self.assertNotContains(options, 'Mortgage Guidance for Your Property Plans')
        self.assertNotContains(options, 'Residential Mortgage')

        self.assertEqual(calculator.status_code, 200)
        self.assertTemplateUsed(calculator, 'mortgages/calculator.html')
        self.assertContains(
            calculator,
            '<a href="/mortgages/calculator/" aria-current="page">Calculator</a>',
            html=True,
        )
        self.assertContains(calculator, '<main id="main-content">', html=True)
        self.assertContains(calculator, 'class="kv-footer" id="contact"')
        self.assertNotContains(calculator, 'id="home-price-range"')
        self.assertNotContains(calculator, 'Plan your monthly')

    def test_home_property_type_cards_use_local_images(self):
        images = (
            'residential-house.jpg',
            'apartment-building.jpg',
            'commercial-building.jpg',
            'townhouse.jpg',
            'villa.jpg',
            'investment-property.jpg',
        )

        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        for image in images:
            with self.subTest(image=image):
                self.assertContains(
                    response,
                    f'src="/static/images/property/{image}"',
                )
