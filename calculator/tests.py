from django.test import TestCase
from django.urls import reverse


class CalculatorTests(TestCase):
    def test_addition(self):
        response = self.client.post(reverse('calculator'), {
            'number_a': '12.5',
            'number_b': '7.5',
            'operation': 'add',
        })

        self.assertContains(response, 'Natija:')
        self.assertContains(response, '20')

    def test_division_by_zero(self):
        response = self.client.post(reverse('calculator'), {
            'number_a': '10',
            'number_b': '0',
            'operation': 'divide',
        })

        self.assertContains(response, 'Nolga bo‘lish mumkin emas.')
