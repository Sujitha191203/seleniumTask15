from pages.login_page import LoginPage
from pages.home_page import HomePage
import openpyxl
from datetime import datetime

def test_login(driver):

    workbook = openpyxl.load_workbook(r"C:\guvi\guvi_task.xlsx")
    sheet = workbook["Sheet1"]

    for row in range(2, sheet.max_row + 1):

        username = sheet.cell(row=row, column=2).value
        password = sheet.cell(row=row, column=3).value

        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

        login = LoginPage(driver)
        login.login(username, password)

        sheet.cell(row=row, column=4).value = datetime.now().strftime("%d-%m-%Y")
        sheet.cell(row=row, column=5).value = datetime.now().strftime("%H:%M:%S")

        if "dashboard" in driver.current_url.lower():
            sheet.cell(row=row, column=7).value = "Test Passed"

            home = HomePage(driver)
            home.logout()
        else:
            sheet.cell(row=row, column=7).value = "Test Failed"

    workbook.save(r"C:\guvi\guvi_task.xlsx")
    workbook.close()