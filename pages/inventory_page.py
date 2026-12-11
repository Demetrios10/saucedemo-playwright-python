"""Catálogo de produtos."""

from pages.product_list_page import ProductListPage


class InventoryPage(ProductListPage):
    def add_products(self, names):
        for name in names:
            self.product(name).add_button.click()
        return self
