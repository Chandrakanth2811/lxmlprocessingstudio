import streamlit as st
from Processors import xml_processor
from Processors import html_processor

from io import BytesIO


# ------------------------------------
# Page Configuration
# ------------------------------------

st.set_page_config(
    page_title="LXML Processing Studio",
    layout="wide"
)


st.title("🔎 LXML Processing Studio")

st.write(
    """
    A Streamlit application demonstrating
    XML and HTML processing using the lxml library.
    """
)


# ------------------------------------
# Main Navigation
# ------------------------------------

option = st.sidebar.selectbox(
    "Select Module",
    [
        "XML Processing (lxml.etree)",
        "HTML Processing (lxml.html)"
    ]
)



# =====================================================
# XML PROCESSING
# =====================================================

if option == "XML Processing (lxml.etree)":

    st.header("📄 XML Processing")

    uploaded_file = st.file_uploader(
        "Upload XML File",
        type=["xml"]
    )


    if uploaded_file:

        try:

            # Parse XML
            tree = xml_processor.parse_xml(
                uploaded_file
            )

            root = xml_processor.get_root(tree)


            st.success(
                "XML Parsed Successfully"
            )


            tabs = st.tabs(
                [
                    "View XML",
                    "Tree Structure",
                    "XPath Search",
                    "Modify XML",
                    "Validation"
                ]
            )


            # --------------------------------
            # View XML
            # --------------------------------

            with tabs[0]:

                st.subheader(
                    "Formatted XML"
                )

                st.code(
                    xml_processor.pretty_print(root),
                    language="xml"
                )


            # --------------------------------
            # Tree View
            # --------------------------------

            with tabs[1]:

                st.subheader(
                    "XML Tree"
                )


                def display_tree(element, level=0):

                    output = (
                        "   " * level
                        + element.tag
                    )

                    st.write(output)

                    for child in element:
                        display_tree(
                            child,
                            level + 1
                        )


                display_tree(root)



            # --------------------------------
            # XPath
            # --------------------------------

            with tabs[2]:

                st.subheader(
                    "XPath Explorer"
                )


                xpath_query = st.text_input(
                    "Enter XPath",
                    "//"
                )


                if st.button(
                    "Execute XPath"
                ):

                    results = (
                        xml_processor.execute_xpath(
                            root,
                            xpath_query
                        )
                    )


                    st.write(
                        "Results:",
                        len(results)
                    )


                    for result in results:

                        if hasattr(
                            result,
                            "tag"
                        ):

                            st.code(
                                result.tag
                                + ": "
                                + str(result.text)
                            )

                        else:

                            st.write(result)



            # --------------------------------
            # Modify XML
            # --------------------------------

            with tabs[3]:

                st.subheader(
                    "Add XML Element"
                )


                parent = st.text_input(
                    "Parent Tag"
                )

                child = st.text_input(
                    "New Tag"
                )

                value = st.text_input(
                    "Value"
                )


                if st.button(
                    "Add Element"
                ):


                    parent_nodes = (
                        root.findall(
                            ".//" + parent
                        )
                    )


                    if parent_nodes:

                        xml_processor.add_element(
                            parent_nodes[0],
                            child,
                            value
                        )


                        st.success(
                            "Element Added"
                        )


                        st.code(
                            xml_processor.pretty_print(root),
                            language="xml"
                        )

                    else:

                        st.error(
                            "Parent not found"
                        )



            # --------------------------------
            # Validation
            # --------------------------------

            with tabs[4]:

                st.subheader(
                    "XML Schema Validation"
                )


                xsd_file = st.file_uploader(
                    "Upload XSD File",
                    type=["xsd"]
                )


                if xsd_file:


                    valid = (
                        xml_processor.validate_xml(
                            tree,
                            xsd_file
                        )
                    )


                    if valid:

                        st.success(
                            "XML is Valid"
                        )

                    else:

                        st.error(
                            "XML Validation Failed"
                        )


        except Exception as e:

            st.error(e)




# =====================================================
# HTML PROCESSING
# =====================================================


else:


    st.header(
        "🌐 HTML Processing"
    )


    uploaded_html = st.file_uploader(
        "Upload HTML File",
        type=["html"]
    )


    if uploaded_html:


        try:


            tree = (
                html_processor.parse_html(
                    uploaded_html
                )
            )


            st.success(
                "HTML Parsed Successfully"
            )


            tabs = st.tabs(
                [
                    "Extract Links",
                    "Headings",
                    "Page Text",
                    "Tables",
                    "Modify HTML"
                ]
            )



            # --------------------------------
            # Links
            # --------------------------------

            with tabs[0]:


                st.subheader(
                    "Links Found"
                )


                links = (
                    html_processor.extract_links(
                        tree
                    )
                )


                for link in links:

                    st.write(link)



            # --------------------------------
            # Headings
            # --------------------------------

            with tabs[1]:


                headings = (
                    html_processor.extract_headings(
                        tree
                    )
                )


                st.subheader(
                    "Headings"
                )


                for h in headings:

                    st.write(h)



            # --------------------------------
            # Text
            # --------------------------------

            with tabs[2]:


                text = (
                    html_processor.extract_text(
                        tree
                    )
                )


                st.text_area(
                    "Page Content",
                    text,
                    height=300
                )



            # --------------------------------
            # Tables
            # --------------------------------

            with tabs[3]:


                tables = (
                    html_processor.extract_tables(
                        tree
                    )
                )


                for table in tables:

                    st.dataframe(
                        table
                    )



            # --------------------------------
            # Modify HTML
            # --------------------------------

            with tabs[4]:


                tag = st.text_input(
                    "New HTML Tag",
                    "h2"
                )


                text = st.text_input(
                    "Text"
                )


                if st.button(
                    "Add Element"
                ):


                    html_processor.add_element(
                        tree,
                        tag,
                        text
                    )


                    output = (
                        html_processor.html_to_string(
                            tree
                        )
                    )


                    st.code(
                        output,
                        language="html"
                    )


                    st.download_button(
                        "Download HTML",
                        output,
                        file_name="modified.html"
                    )


        except Exception as e:

            st.error(e)