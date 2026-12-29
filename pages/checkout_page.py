"""Informações, resumo e confirmação do pedido de demonstração."""

from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.product_list_page import ProductListPage
from support.money import money

if TYPE_CHECKING:
    from pages.cart_page import CartPage
    from pages.inventory_page import InventoryPage


class CheckoutInformationPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.first_name = page.get_by_test_id("firstName")
        self.last_name = page.get_by_test_id("lastName")
        self.postal_code = page.get_by_test_id("postalCode")

    def continue_with(
        self, first_name: str = "", last_name: str = "", postal_code: str = ""
    ) -> CheckoutOverviewPage:
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)
        self.page.get_by_test_id("continue").click()
        return CheckoutOverviewPage(self.page)

    def cancel(self) -> CartPage:
        from pages.cart_page import CartPage

        self.page.get_by_test_id("cancel").click()
        return CartPage(self.page)


class CheckoutOverviewPage(ProductListPage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.subtotal = page.get_by_test_id("subtotal-label")
        self.tax = page.get_by_test_id("tax-label")
        self.total = page.get_by_test_id("total-label")

    def amounts(self) -> tuple[Decimal, Decimal, Decimal]:
        subtotal = money(self.subtotal.inner_text())
        tax = money(self.tax.inner_text())
        total = money(self.total.inner_text())
        return subtotal, tax, total

    def finish(self) -> CheckoutCompletePage:
        self.page.get_by_test_id("finish").click()
        return CheckoutCompletePage(self.page)


class CheckoutCompletePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.heading = page.get_by_test_id("complete-header")
        self.message = page.get_by_test_id("complete-text")

    def back_home(self) -> InventoryPage:
        from pages.inventory_page import InventoryPage

        self.page.get_by_test_id("back-to-products").click()
        return InventoryPage(self.page)
