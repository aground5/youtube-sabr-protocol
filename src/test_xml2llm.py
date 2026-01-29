import unittest
import xml.etree.ElementTree as ET
import base64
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

    def test_base64_decoding(self):
        original_text = "Hello World"
        encoded = base64.b64encode(original_text.encode('utf-8')).decode('utf-8')
        elem = ET.fromstring(f'<root base64="true">{encoded}</root>')

        result = elem_to_dict(elem)
        # Should contain decoded text
        self.assertEqual(result.get('#text'), original_text)
        # Should still contain attribute
        self.assertEqual(result.get('@base64'), "true")

    def test_base64_invalid(self):
        # Invalid base64, should keep original
        invalid_b64 = "NotBase64!!"
        elem = ET.fromstring(f'<root base64="true">{invalid_b64}</root>')

        result = elem_to_dict(elem)
        self.assertEqual(result.get('#text'), invalid_b64)

if __name__ == '__main__':
    unittest.main()
