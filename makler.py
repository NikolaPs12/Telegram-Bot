from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import time
import json




def makler_monitor(current_offset, new_offset, url):
    print("Запущен поиск обьявлений")
    options = Options()

    # Firefox-антидетект (то, что реально поддерживается)
    options.set_preference("dom.webdriver.enabled", False)
    options.set_preference("useAutomationExtension", False)
    options.set_preference("media.navigator.enabled", False)
    options.set_preference("privacy.trackingprotection.enabled", False)
    options.add_argument("--headless")

    service = Service(executable_path=r"D:\tele_bot\driver\geckodriver.exe")
    driver = webdriver.Firefox(service=service, options=options)

    try:
        print("прошел проверку")
        driver.get("https://makler.md/")

        # JS-инъекция ПОСЛЕ загрузки страницы (единственно возможный вариант в Firefox)
        driver.execute_script("""
            delete window.cdc_adoQpoasnfa76fcZLmcfl_Array;
            delete window.cdc_adoQpoasnfa76fcZLmcfl_Promise;
            delete window.cdc_adoQpoasnfa76fcZLmcfl_Symbol;

            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
        """)
        wait = WebDriverWait(driver, 10)
        
        driver.get(url=url)
        # Переход в категории
        # wait.until(
        #     EC.element_to_be_clickable((By.XPATH, "//a[@href='/ru/categories']"))
        # ).click()

        # # Мониторы
        # wait.until(
        #     EC.element_to_be_clickable((
        #         By.XPATH,
        #         "//a[contains(@href, 'peripherals/monitors')]"
        #     ))
        # ).click()

        # Регион
        wait.until(
            EC.element_to_be_clickable((By.XPATH, "//label[@for='region3']"))
        ).click()

        # Ждём появления объявлений
        wait.until(
            EC.presence_of_element_located((By.TAG_NAME, "article"))
        )

        html = driver.page_source

        soup = BeautifulSoup(html, "lxml")

        product_list = []
        for article in soup.select("article")[current_offset:new_offset]:
            title = article.select_one(".ls-detail_anUrl")
            price = article.select_one(".priceBox")
            descript = article.select_one(".ls-detail_infoBlock")
            link_block = article.select_one("a.ls-detail_anUrl")
            link = link_block.get("href") if link_block else None

            product_list.append({
                "price": price.get_text(strip=True) if price else "NOT FOUND",
                "title": title.get_text(strip=True) if title else "NOT FOUND",
                "descript": descript.get_text(strip=True) if descript else "NOT FOUND",
                "link": "https://makler.md" + link if link else "NOT FOUND"
            })

        return product_list
    except Exception as e:
        print(e)

    finally:
        driver.quit()
    


if __name__ == "__main__":
    makler_monitor()
