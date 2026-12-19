from unittest.mock import patch

from django.db import OperationalError
from django.test import TestCase
from django.urls import reverse


class HealthCheckTests(TestCase):
    def test_health_ok_without_login(self):
        response = self.client.get(reverse('health'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
                         "status": "ok", "database": "connected"})

    def test_health_returns_503_when_db_fails(self):
        with patch('core.views.connection.cursor',
                   side_effect=OperationalError("secret details")):
            response = self.client.get(reverse('health'))
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {
                         "status": "error", "database": "unavailable"})
        self.assertNotIn("secret", response.content.decode())
