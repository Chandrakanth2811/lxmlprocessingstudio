from lxml import html
from lxml.html import tostring
import pandas as pd



# ---------------------------------------
# Parse HTML
# ---------------------------------------

def parse_html(file):

    """
    Converts HTML file into an lxml HTML tree
    """

    tree = html.parse(file)

    return tree



# ---------------------------------------
# Parse HTML String
# ---------------------------------------

def parse_html_string(content):

    """
    Parse HTML content directly
    """

    tree = html.fromstring(content)

    return tree



# ---------------------------------------
# Extract Links
# ---------------------------------------

def extract_links(tree):

    """
    Extract all hyperlinks
    """

    links = tree.xpath("//a/@href")

    return links



# ---------------------------------------
# Extract Headings
# ---------------------------------------

def extract_headings(tree):

    """
    Extract h1,h2,h3 headings
    """

    headings = tree.xpath(
        "//h1/text() | //h2/text() | //h3/text()"
    )

    return headings



# ---------------------------------------
# Extract Page Text
# ---------------------------------------

def extract_text(tree):

    """
    Extract all visible text
    """

    return tree.text_content()



# ---------------------------------------
# Extract Tables
# ---------------------------------------

def extract_tables(tree):

    """
    Converts HTML tables into pandas DataFrames
    """

    tables = tree.xpath("//table")

    dataframe_list = []


    for table in tables:

        rows = []

        for row in table.xpath(".//tr"):

            cells = row.xpath(
                ".//th/text() | .//td/text()"
            )

            rows.append(cells)


        if rows:

            df = pd.DataFrame(rows)

            dataframe_list.append(df)


    return dataframe_list



# ---------------------------------------
# Find Elements using XPath
# ---------------------------------------

def xpath_search(tree, query):

    return tree.xpath(query)



# ---------------------------------------
# Add HTML Element
# ---------------------------------------

def add_element(tree, tag, text):

    body = tree.xpath("//body")[0]

    new_element = html.Element(tag)

    new_element.text = text


    body.append(new_element)


    return tree



# ---------------------------------------
# Convert HTML back to string
# ---------------------------------------

def html_to_string(tree):

    return tostring(
        tree,
        pretty_print=True,
        encoding="unicode"
    )