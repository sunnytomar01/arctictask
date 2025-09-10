from django.test import TestCase
from django.urls import reverse

class HelloWorldViewTests(TestCase):
    def test_hello_world_view(self):
        response = self.client.get(reverse('hello_world'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Hello World")

    def test_form_submission(self):
        response = self.client.post(reverse('hello_world'), {'name': 'Test User'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Hello Test User")