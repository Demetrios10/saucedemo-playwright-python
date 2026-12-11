"""Elementos comuns nas telas que exibem uma lista de produtos."""

from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.product_component import ProductComponent


class ProductListPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.items = page.get_by_test_id("inventory-item")
        self.names = page.get_by_test_id("inventory-item-name")

    def product(self, name: str) -> ProductComponent:
        return ProductComponent(self.page, name)
