from .base_page import BasePage
from .locators import ProductPageLocators

class ProductPage(BasePage):
    def go_to_product_page(self):
        link = self.browser.find_element(*ProductPageLocators.PRODUCT_LINK)
        link.click()

    def should_be_product_page(self):
        # Проверки что мы на странице товара
        self.should_be_add_to_basket_button()

    def should_be_add_to_basket_button(self):
        # Проверка что кнопка добавления в корзину присутствует
        assert self.is_element_present(
            *ProductPageLocators.PRODUCT_LINK), "Add to basket button is not presented"

    def should_not_be_success_message(self):
        assert self.is_not_element_present(*ProductPageLocators.SUCCESS_MESSAGE), \
            "Success message is presented, but should not be"

    def should_is_disappeared(self):
        assert self.is_disappeared(*ProductPageLocators.SUCCESS_MESSAGE), \
            "Success message is presented, but should not be"