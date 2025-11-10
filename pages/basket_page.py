from .base_page import BasePage
from .locators import BaskerPageLocators

class BasketPage(BasePage):
    def should_basker_item_out(self):
        assert self.is_not_element_present(*BaskerPageLocators.BASKER_ITEM), \
            "Basker item is presented, but should not be"

    def should_pass_message(self):
        assert self.is_element_present(*BaskerPageLocators.PASS_MESSAGE), "Pass message is presented"