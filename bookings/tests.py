from datetime import date, time

from django.test import TestCase
from rest_framework.test import APIClient

from .models import Parent, LSAProfile, BookingRequest


class BookingAPITest(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.parent = Parent.objects.create(
            name="Test Parent",
            email="testparent@example.com",
            phone="9999999999",
        )

        self.lsa1 = LSAProfile.objects.create(
            name="Test LSA",
            email="testlsa@example.com",
            location="Dubai",
            skills="Autism support",
            hourly_rate=150,
            is_available=True,
        )

        self.lsa2 = LSAProfile.objects.create(
            name="Second LSA",
            email="secondlsa@example.com",
            location="Dubai",
            skills="Learning support",
            hourly_rate=120,
            is_available=True,
        )

    def booking_data(self, lsa, start, end):
        return {
            "parent": self.parent.id,
            "lsa": lsa.id,
            "requested_date": "2026-08-20",
            "start_time": start,
            "end_time": end,
        }

    def test_create_booking(self):
        response = self.client.post(
            "/api/bookings/",
            self.booking_data(
                self.lsa1,
                "10:00:00",
                "11:00:00",
            ),
            format="json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(BookingRequest.objects.count(), 1)

    def test_double_booking_is_rejected(self):
        first = self.client.post(
            "/api/bookings/",
            self.booking_data(
                self.lsa1,
                "10:00:00",
                "11:00:00",
            ),
            format="json",
        )

        self.assertEqual(first.status_code, 201)

        second = self.client.post(
            "/api/bookings/",
            self.booking_data(
                self.lsa1,
                "10:00:00",
                "11:00:00",
            ),
            format="json",
        )

        self.assertEqual(second.status_code, 409)
        self.assertEqual(BookingRequest.objects.count(), 1)

    def test_different_lsa_can_be_booked(self):
        first = self.client.post(
            "/api/bookings/",
            self.booking_data(
                self.lsa1,
                "10:00:00",
                "11:00:00",
            ),
            format="json",
        )

        second = self.client.post(
            "/api/bookings/",
            self.booking_data(
                self.lsa2,
                "10:00:00",
                "11:00:00",
            ),
            format="json",
        )

        self.assertEqual(first.status_code, 201)
        self.assertEqual(second.status_code, 201)
        self.assertEqual(BookingRequest.objects.count(), 2)