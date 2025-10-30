# 16.1 - Scrape and Parse Text From Websites
# Solutions to review exercises

# Refactored to use utils module

from utils.web_utils import fetch_html, extract_text_from_html, extract_text_with_regex

# Exercise 1
# Get the full HTML from the "dionysus" page
url = "http://olympus.realpython.org/profiles/dionysus"
html_text = fetch_html(url)

# Exercise 2
# Get the "Name" and "Favorite Color" using .find()
for tag in ["Name: ", "Favorite Color: "]:
    result = extract_text_from_html(html_text, tag)
    print(result)


# Exercise 3
# Get the "Name" and "Favorite Color" using regular expressions

# Match anything up until a new line or HTML tag; non-greedy
for tag in ["Name: .*?[\n<]", "Favorite Color: .*?[\n<]"]:
    result = extract_text_with_regex(html_text, tag)
    print(result)