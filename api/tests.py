from django.test import TestCase
from django.urls import reverse
from .models import admindata, agent

class AgentUniquenessTests(TestCase):
    def setUp(self):
        admindata.objects.create(username="admin", password="secret")
        session = self.client.session
        session["admin_username"] = "admin"
        session.save()
        self.first = agent.objects.create(first_name="First", last_name="Agent", username="agent.one", email="one@example.com", mobile="9000000001", password="secret", date_joined="01/01/2026", bank="Test Bank")

    def payload(self, **changes):
        data = {"first_name":"Second", "last_name":"Agent", "username":"agent.two", "email":"two@example.com", "mobile":"9000000002", "password":"secret", "date_joined":"2026-01-01", "bank":"Test Bank", "agentPrinterCode":"P2", "subscription_period":"1 Year"}
        data.update(changes)
        return data

    def assert_create_rejects(self, **duplicate):
        response = self.client.post(reverse("create-agent"), self.payload(**duplicate))
        self.assertRedirects(response, reverse("agents"))
        self.assertEqual(agent.objects.count(), 1)

    def test_create_rejects_duplicate_username(self):
        self.assert_create_rejects(username="AGENT.ONE")

    def test_create_rejects_duplicate_email(self):
        self.assert_create_rejects(email="ONE@EXAMPLE.COM")

    def test_create_rejects_duplicate_mobile(self):
        self.assert_create_rejects(mobile="9000000001")

    def assert_update_rejects(self, **duplicate):
        second = agent.objects.create(first_name="Second", last_name="Agent", username="agent.two", email="two@example.com", mobile="9000000002", password="secret", date_joined="01/01/2026", bank="Test Bank")
        response = self.client.post(reverse("update-agent", args=[second.pk]), self.payload(**duplicate))
        self.assertRedirects(response, reverse("agents"))
        second.refresh_from_db()
        self.assertEqual((second.username, second.email, second.mobile), ("agent.two", "two@example.com", "9000000002"))

    def test_update_rejects_duplicate_username(self):
        self.assert_update_rejects(username="AGENT.ONE")

    def test_update_rejects_duplicate_email(self):
        self.assert_update_rejects(email="ONE@EXAMPLE.COM")

    def test_update_rejects_duplicate_mobile(self):
        self.assert_update_rejects(mobile="9000000001")

    def test_update_allows_own_identity_fields(self):
        response = self.client.post(reverse("update-agent", args=[self.first.pk]), self.payload(username="agent.one", email="one@example.com", mobile="9000000001"))
        self.assertRedirects(response, reverse("agents"))
        self.first.refresh_from_db()
        self.assertEqual(self.first.username, "agent.one")

class AgentAvailabilityTests(TestCase):
    def setUp(self):
        admindata.objects.create(username="admin", password="secret")
        session = self.client.session
        session["admin_username"] = "admin"
        session.save()
        self.first = agent.objects.create(
            first_name="First", last_name="Agent", username="agent.one",
            email="one@example.com", mobile="9000000001", password="secret",
            date_joined="01/01/2026", bank="Test Bank",
        )
        self.url = reverse("validate-agent-unique")

    def check(self, field, value, **extra):
        return self.client.get(self.url, {"field": field, "value": value, **extra})

    def test_duplicate_username_is_reported_case_insensitively(self):
        response = self.check("username", "AGENT.ONE")
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.json()["available"])

    def test_duplicate_email_is_reported_case_insensitively(self):
        self.assertFalse(self.check("email", "ONE@EXAMPLE.COM").json()["available"])

    def test_duplicate_mobile_is_reported(self):
        self.assertFalse(self.check("mobile", "9000000001").json()["available"])

    def test_new_values_are_available(self):
        for field, value in (("username", "new.agent"), ("email", "new@example.com"), ("mobile", "9000000002")):
            with self.subTest(field=field):
                self.assertTrue(self.check(field, value).json()["available"])

    def test_update_can_keep_own_values(self):
        for field, value in (("username", "agent.one"), ("email", "one@example.com"), ("mobile", "9000000001")):
            with self.subTest(field=field):
                self.assertTrue(self.check(field, value, exclude_id=self.first.pk).json()["available"])

    def test_endpoint_requires_admin_session(self):
        self.client.session.flush()
        response = self.check("username", "agent.one")
        self.assertEqual(response.status_code, 401)

class DateDisplayFilterTests(TestCase):
    def test_indian_date_formats_supported_database_values(self):
        from api.templatetags.date_extras import indian_date
        self.assertEqual(indian_date("2026-06-30"), "30/06/2026")
        self.assertEqual(indian_date("30-06-2027"), "30/06/2027")
        self.assertEqual(indian_date("30/06/2026"), "30/06/2026")

    def test_indian_datetime_uses_day_month_year_and_24_hour_time(self):
        from datetime import datetime
        from api.templatetags.date_extras import indian_datetime
        self.assertEqual(indian_datetime(datetime(2026, 7, 13, 11, 48)), "13/07/2026 11:48")
