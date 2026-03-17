from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options


def get_driver():

    edge_options = Options()
    edge_options.add_argument("--start-maximized")

    service = Service("msedgedriver.exe")  # LOCAL DRIVER FILE

    driver = webdriver.Edge(service=service, options=edge_options)

    return driver