from django.test import TestCase
from django.urls import reverse

from .models import RSVP


class WeddingHomePageTests(TestCase):
    def test_home_page_works(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Jen &amp; Simon")

    def test_home_page_links_to_rsvp_page(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "href=\"/rsvp/\"")

    def test_rsvp_submission_saves_entry(self):
        response = self.client.post(
            reverse("rsvp"),
            {
                "name": "Alex",
                "email": "alex@example.com",
                "attending": True,
                "guests": 2,
                "dietary_requirements": "Vegetarian",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(RSVP.objects.count(), 1)
        self.assertEqual(RSVP.objects.get().name, "Alex")


class WeddingTravelPageTests(TestCase):
    def test_travel_info_page_works(self):
        response = self.client.get(reverse("travel_info"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Travel Information")

    def test_travel_info_page_has_link_back_to_home(self):
        response = self.client.get(reverse("travel_info"))
        self.assertContains(response, "Back to Home")
        self.assertContains(response, 'href="/"')
