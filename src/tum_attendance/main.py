import pathlib
import time

import requests
import typer
from bs4 import BeautifulSoup
from tum_attendance.helpers import (
    username_password_get,
    get_attendance_table,
    get_fee_table,
    get_semester_table,
    login_tum,
    read_cookie,
)
from rich.console import Console
from typing import Annotated


def main(view: Annotated[str, typer.Argument(help="The view to render | 'attendance' | 'semester' | 'fees' ")]):
    """
    `view` could be:\n
    "attendance" - renders attendance table\n
    "semester" - renders semester table\n
    "fees" - renders fee table\n

    """

    username_password_get()

    pwd = pathlib.Path("/home/awais/code-playground/tum-attendance")
    cookie_file = pwd / "cookie"

    session = requests.Session()

    # if cookie file isn't there or around 55 mins have passed, new login for new cookie
    if not cookie_file.is_file() or time.time() - cookie_file.stat().st_mtime > 3400:
        login_tum(session, cookie_file)

    cookies = read_cookie(cookie_file)

    console = Console()

    if view == "attendance":
        dashboard_url = "https://my.tum.edu.pk/dashboard/"
        response = session.get(dashboard_url, cookies=cookies)
        soup = BeautifulSoup(response.text, "html.parser")

        attendance_table = get_attendance_table(soup)
        console.print(attendance_table)

    elif view == "semester":
        dashboard_url = "https://my.tum.edu.pk/dashboard/"
        response = session.get(dashboard_url, cookies=cookies)
        soup = BeautifulSoup(response.text, "html.parser")
    
        semester_table = get_semester_table(soup)
        console.print(semester_table)

    elif view == "fees":
        fee_url = "https://my.tum.edu.pk/regular-fee/"
        fee_page = session.get(fee_url, cookies=cookies)
        fee_page_soup = BeautifulSoup(fee_page.text, "html.parser")
        
        fee_table = get_fee_table(fee_page_soup)
        console.print(fee_table)


if __name__ == "__main__":
    typer.run(main)
