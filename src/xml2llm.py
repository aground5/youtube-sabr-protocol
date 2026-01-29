import argparse
import json
import xml.etree.ElementTree as ET
import sys
import base64

def elem_to_dict(elem):
    """
    Recursively converts an XML element to a dictionary.
    """
    d = {}

    # Handle attributes
    if elem.attrib:
        for k, v in elem.attrib.items():
            d['@' + k] = v

    # Handle text content
    text = elem.text.strip() if elem.text else ""

    # Decode base64 if the attribute says so
    if elem.get('base64') == 'true' and text:
        try:
            decoded_bytes = base64.b64decode(text)
            text = decoded_bytes.decode('utf-8', errors='replace')
        except Exception:
            # If decoding fails, keep original text
            pass

    if text:
        # If there are no attributes and no children, the element is just the text
        if not elem.attrib and len(elem) == 0:
            return text
        d['#text'] = text

    # Handle children
    for child in elem:
        child_data = elem_to_dict(child)
        tag = child.tag

        if tag in d:
            if isinstance(d[tag], list):
                d[tag].append(child_data)
            else:
                d[tag] = [d[tag], child_data]
        else:
            d[tag] = child_data

    return d

def main():
    parser = argparse.ArgumentParser(description="Convert XML to LLM-friendly JSON format.")
    parser.add_argument('file', help="Path to the XML file")

    args = parser.parse_args()

    try:
        tree = ET.parse(args.file)
        root = tree.getroot()

        result = {root.tag: elem_to_dict(root)}

        print(json.dumps(result, indent=2, ensure_ascii=False))

    except ET.ParseError as e:
        print(f"Error parsing XML: {e}", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print(f"Error: File '{args.file}' not found.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
