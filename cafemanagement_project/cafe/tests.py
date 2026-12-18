from decimal import Decimal

from django.test import TestCase

from .models import Cafe, MenuItem


class CafeManagementTests(TestCase):
    def test_create_and_list_cafe(self):
        response = self.client.post(
            "/cafes/add/",
            {
                "name": "Greenhouse Cafe",
                "location": "12 Garden Street",
                "opening_time": "08:00",
                "closing_time": "18:30",
            },
        )

        self.assertRedirects(response, "/")
        self.assertContains(self.client.get("/"), "Greenhouse Cafe")
        self.assertContains(self.client.get("/"), "12 Garden Street")

    def test_menu_item_is_shown_with_price(self):
        cafe = Cafe.objects.create(
            name="Corner Cafe",
            location="Market Road",
            opening_time="07:00",
            closing_time="17:00",
        )

        response = self.client.post(
            f"/cafes/{cafe.pk}/menu/add/",
            {"name": "Cappuccino", "price": "145.50"},
        )

        self.assertRedirects(response, "/")
        self.assertContains(self.client.get("/"), "Cappuccino")
        self.assertContains(self.client.get("/"), "145.50")
        self.assertEqual(MenuItem.objects.get(cafe=cafe).price, Decimal("145.50"))

    def test_menu_item_price_cannot_be_negative(self):
        cafe = Cafe.objects.create(
            name="Corner Cafe",
            location="Market Road",
            opening_time="07:00",
            closing_time="17:00",
        )

        response = self.client.post(
            f"/cafes/{cafe.pk}/menu/add/",
            {"name": "Tea", "price": "-5.00"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(MenuItem.objects.filter(cafe=cafe).count(), 0)
