"""Contratos do Page Object de checkout sem dependência do site."""

from decimal import Decimal
from unittest import TestCase
from unittest.mock import Mock

from pages.checkout_page import CheckoutOverviewPage


class TestCheckoutOverview(TestCase):
    def test_amounts_preserves_order_and_decimal_precision(self):
        page = Mock()
        subtotal = Mock()
        tax = Mock()
        total = Mock()
        subtotal.inner_text.return_value = "Item total: $105.96000000000001"
        tax.inner_text.return_value = "Tax: $8.48"
        total.inner_text.return_value = "Total: $114.44"
        elements = {"subtotal-label": subtotal, "tax-label": tax, "total-label": total}
        page.get_by_test_id.side_effect = lambda name: elements.get(name, Mock())

        checkout = CheckoutOverviewPage(page)

        self.assertEqual(
            checkout.amounts(),
            (Decimal("105.96"), Decimal("8.48"), Decimal("114.44")),
        )
