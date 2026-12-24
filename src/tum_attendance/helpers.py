import keyring
from bs4 import BeautifulSoup
from bs4.element import Tag
from rich.table import Table


def username_password_get():
    """
    If `tumusername` or `tumpassword` not present in keyring already, it prompts and gets user input
    and saves to keyring.
    If present, it just prints their values
    """
    if not keyring.get_password("system", "tumusername") or not keyring.get_password(
        "system", "tumpassword"
    ):
        tumusername = input("Enter TUM username: ")
        tumpassword = input("Enter TUM password: ")

        keyring.set_password("system", "tumusername", tumusername)
        keyring.set_password("system", "tumpassword", tumpassword)


def read_cookie(cookie_file_path):
    """
    Reads the cookie file at given `cookie_file_path`
    and returns `{"PHPSESSID": cookie_val}` dict
    """
    cookie_val = ""
    with open(cookie_file_path, "r") as f:
        cookie_val = f.readline()
    cookies = {"PHPSESSID": cookie_val}
    return cookies


def write_cookie(cookie_file_path, cookie_val):
    """
    Writes `cookie_val` on given `cookie_file_path`, overwriting everything.
    """
    with open(cookie_file_path, "w") as f:
        f.write(cookie_val)


def login_tum(session, cookie_file_path):
    """
    Attemps login at my.tum.edu.pk with given `session` object.
    Reads login info from keyring and forms payload.
    Calls `write_cookie` to write cookie value to `cookie_file_path`
    """
    login_url = "https://my.tum.edu.pk/ajax/login/"
    payload = {
        "txtUsername": keyring.get_password("system", "tumusername"),
        "txtPassword": keyring.get_password("system", "tumpassword"),
    }
    res = session.post(login_url, data=payload)
    write_cookie(cookie_file_path, res.cookies["PHPSESSID"])


def html_table_parse(table: Tag, start_row_index: int):
    """
    Parses given html `table` as BeautifulSoup's Tag and returns a python structure
    of the data from the table.
    It returns a list of lists structure where each inside list corresponds to a row.
    `start_row_index` specifies from which row onwards, the data is needed.
    """

    rows = []
    trs = table.find_all("tr")
    for tr in trs[start_row_index:]:
        rows.append([td.string for td in tr if td.string != "\n"])
    return rows


def get_attendance_table(soup: BeautifulSoup):
    """
    This function returns the attendance table.
    Takes the `soup: BeautifulSoup` as input and returns a rich Table object ready to be rendered.
    """
    table_tag = (
        soup.find("h5", string="Attendance Summary")
        .find_next_sibling()
        .find_next_sibling()
        .table
    )
    attendance_table = Table(title="Attendance Summary", highlight=True)

    attendance_table.add_column("#")
    attendance_table.add_column("Subject")
    attendance_table.add_column("Teacher")
    attendance_table.add_column("Lectures Delivered")
    attendance_table.add_column("Attendance %")
    attendance_table.add_column("Lectures Attended")

    for tr in table_tag.find_all("tr")[1:]:
        tds = [td.string for td in tr.find_all("td")]
        attendance_table.add_row(*tds)

    return attendance_table


def get_semester_table(soup: BeautifulSoup):
    """
    This function returns the semester table.
    Takes the `soup: BeautifulSoup` as input and returns a rich Table object ready to be rendered.
    """
    table_tag = (
        soup.find("h5", string="Semester # 1 (Fall 2026)")
        .find_next_sibling()
        .find_next_sibling()
        .table
    )

    semester_table = Table(title="Semester # 1 (Fall 2026)", highlight=True)
    semester_table.add_column("#")
    semester_table.add_column("Subject")
    semester_table.add_column("Credit hours(Theory)")
    semester_table.add_column("Credit hours(Practical)")

    for tr in table_tag.find_all("tr")[2:]:
        tds = []
        for td in tr.find_all("td")[:4]:
            if td.string == None:
                tds.append("\n".join([s for s in td.strings]))
            else:
                tds.append(td.string)
        semester_table.add_row(*tds)

    return semester_table


def get_fee_table(soup: BeautifulSoup):
    """
    This function returns the fee table.
    Takes the `soup: BeautifulSoup` as input and returns a rich Table object ready to be rendered.
    """
    table_tag = soup.find("div", class_="table").table

    fee_table = Table(title="Regular fee", highlight=True)

    # add columns first from first row of table
    for td in table_tag.find("tr"):
        if td.string.strip():
            fee_table.add_column(td.string.strip())

    # add rows from td of each tr
    for tr in table_tag.find_all("tr")[1:]:
        tds = [td.string for td in tr.find_all("td")[:-1]]  # skip the last one (-1)
        fee_table.add_row(
            *tds,
            # forming last column download link
            f"[link=https://my.tum.edu.pk/{tr.find_all('td')[5].a['href']}]Download voucher[/link]",
        )
    return fee_table
