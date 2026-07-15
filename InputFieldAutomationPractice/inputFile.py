from selenium import webdriver
from selenium.webdriver.common.by import By
import logging

logging.basicConfig(level=logging.INFO)


def setup():
    logging.info("Starting test")
    driver=webdriver.Edge()
    driver.get("https://qaplayground.com/practice/input-fields")
    return driver

def teardown(driver):
    driver.quit()


def inp_001(driver):
    title = driver.title
    logging.info("Page title: %s", driver.title)
    assert title == "Input Field Automation Practice | QA Playground | QA Playground"
    
    driver.implicitly_wait(1)

    input_label = driver.find_element(by=By.CSS_SELECTOR, value="[data-testid='input-movie-name']")
    logging.info("Typing 'Interstellar' into the input field")
    input_label.send_keys("Interstellar")

    input_value = input_label.get_attribute("value")
    logging.info("Captured input value: %s", input_value)
    assert input_value == "Interstellar"



def main():
    driver = None
    try:
        driver = setup()
        inp_001(driver)
    except Exception as e:
        logging.exception(f"An error has occurred: {e}")
    finally:
        if driver: teardown(driver)



if __name__ == "__main__":
    main()