import pytest
from selenium import webdriver

@pytest.fixture
def mobile_browser():
    options = webdriver.ChromeOptions()
    screen = {'width': 390, 'height': 844, 'pixelRatio': 3}
    options.add_experimental_option('mobileEmulation', {'deviceMetrics': screen})

    with webdriver.Chrome(options=options) as driver:
        yield driver