from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

class HealthCheckTests(APITestCase):

  def test_health_check(self):
    url=reverse("health-check")
    response = self.client.get(url)

    self.assertEqual(
      response.status_code,
      status.HTTP_200_OK
    )

    self.assertEqual(
      response.data["status"],
      "ok"
    )

    self.assertEqual(
      response.data["message"],
      "Construct API is running"
    )

  def test_post_not_allowed(self):
    url = reverse("health-check")
    response = self.client.post(url)

    self.assertEqual(
      response.status_code,
      status.HTTP_405_METHOD_NOT_ALLOWED
    )

# Create your tests here.
