from lxml import etree


def parse_xml(file):

    tree = etree.parse(file)

    return tree



def get_root(tree):

    return tree.getroot()



def pretty_print(root):

    return etree.tostring(
        root,
        pretty_print=True,
        encoding="unicode"
    )



def find_elements(root, path):

    return root.findall(path)



def execute_xpath(root, query):

    return root.xpath(query)



def add_element(parent, tag, value):

    child = etree.SubElement(
        parent,
        tag
    )

    child.text = value

    return parent



def update_element(element, value):

    element.text = value



def remove_element(parent, element):

    parent.remove(element)



def validate_xml(xml_tree, xsd_file):

    schema_doc = etree.parse(xsd_file)

    schema = etree.XMLSchema(schema_doc)

    return schema.validate(xml_tree)