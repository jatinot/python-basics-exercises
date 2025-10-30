from urllib.request import urlopen
from bs4 import BeautifulSoup
import re

def fetch_html(url):
    """Fetch and decode HTML from a URL."""
    html_page = urlopen(url)
    html_text = html_page.read().decode("utf-8")
    return html_text

def extract_text_from_html(html_text, tag):
    """Extract text from HTML using find."""
    tag_start = html_text.find(tag) + len(tag)
    tag_end = html_text[tag_start:].find("<")
    return html_text[tag_start : tag_start + tag_end].strip(" \n")

def extract_text_with_regex(html_text, tag):
    """Extract text from HTML using regular expressions."""
    match_results = re.search(tag, html_text)
    result = re.sub(".*: ", "", match_results.group())
    return result