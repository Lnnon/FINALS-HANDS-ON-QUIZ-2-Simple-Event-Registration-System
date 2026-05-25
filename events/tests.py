from django.test import TestCase
from .models import EventRegistration

class EventRegistrationModelTest(TestCase):

    def setUp(self):
        self.event_registration = EventRegistration.objects.create(
            full_name='John Doe',
            email='john.doe@example.com',
            age=30,
            password='securepassword123'
        )

    def test_event_registration_creation(self):
        self.assertEqual(self.event_registration.full_name, 'John Doe')
        self.assertEqual(self.event_registration.email, 'john.doe@example.com')
        self.assertEqual(self.event_registration.age, 30)
        self.assertEqual(self.event_registration.password, 'securepassword123')

    def test_string_representation(self):
        self.assertEqual(str(self.event_registration), 'John Doe')