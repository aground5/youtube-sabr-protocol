import unittest
import xml.etree.ElementTree as ET
from src.xml2llm import elem_to_dict

class TestXML2LLM(unittest.TestCase):
    def test_simple_element(self):
        elem = ET.fromstring("<root>text</root>")
        expected = "text"
        self.assertEqual(elem_to_dict(elem), expected)

    def test_nested_element(self):
        elem = ET.fromstring("<root><child>text</child></root>")
        expected = {"child": "text"}
        self.assertEqual(elem_to_dict(elem), expected)

    def test_attributes(self):
        elem = ET.fromstring('<root id="1">text</root>')
        expected = {"@id": "1", "#text": "text"}
        self.assertEqual(elem_to_dict(elem), expected)

    def test_list_handling(self):
        elem = ET.fromstring('<root><item>1</item><item>2</item></root>')
        expected = {"item": ["1", "2"]}
        self.assertEqual(elem_to_dict(elem), expected)

    def test_mixed_list_handling(self):
        # One simple item, one complex item
        elem = ET.fromstring('<root><item>1</item><item id="2">2</item></root>')
        expected = {"item": ["1", {"@id": "2", "#text": "2"}]}
        self.assertEqual(elem_to_dict(elem), expected)

if __name__ == '__main__':
    unittest.main()
