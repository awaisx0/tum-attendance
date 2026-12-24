# TUMATTENDANCE - A cli tool to fetch attendance and stuff from my university portal


Video demo: https://youtu.be/HxrNbgGWdlM

### Problem it solves:
I built this little tool so that I can see my attendance directly from my terminal whenever I want. I don't need to go to university portal in a browser, enter my credentials each time and then wait for the page to load. I can now easily access it from my terminal without inputting my credentials. 


### Usage:
```terminal
 Usage: main.py [OPTIONS] {view}                                                                                      
                                                                                                                      
 `view` could be:                                                                                                     
                                                                                                                      
 "attendance" - renders attendance table                                                                              
                                                                                                                      
 "semester" - renders semester table                                                                                  
                                                                                                                      
 "fees" - renders fee table                                                                                           
                                                                                                                      
╭─ Arguments ────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ *    view      <str>  The view to render | 'attendance' | 'semester' | 'fees' [required]                           │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Options ──────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ --help        <bool>  Show this message and exit.                                                                  │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
```

### Description:
In this project I built a cli tool which can log into my university portal, scrape pages from there, parse them and render stuff I want to the terminal.
It works by first logging in to the portal using the user credentials by making a POST request to get back a cookie which it writes to a `cookie` file. Then it reads the `cookie` file for a cookie value.
If cookie file doesn't exist or it's been more than 3400 seconds since file was modified, it re-logins for a new cookie.
Using the cookie it accesses portal pages, scrapes information from there and then renders it to my terminal.

### Libraries and packages this project uses:
- `requests` to make http .get and .post requests to get data.
- `bs4` (BeautifulSoup) for parsing the html.
- `keyring` package to save and read the user login credentials to the system keyring.
- `rich` for the rendering and display of tables and other stuff on cli.
- `typer` for making the basic cli.

### Things I learned:
To do this project, I looked up several things:
- I had to learn about using requests from the documentation.
- I learned about beautiful soup parsing and usage from its documentation as well.
- I learned how to save credentials to keyring using the `keyring` package.
- I touched `rich` for the first time and learned to use it from its docs examples.
- I read typer docs to figure a little how to use it in my project


