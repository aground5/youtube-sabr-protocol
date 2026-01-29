# XML to LLM Converter

A simple command-line tool to convert XML files into an LLM-friendly JSON format.

## Purpose

Large Language Models (LLMs) often handle JSON better than verbose XML. This tool converts XML structures into a concise JSON representation, preserving attributes and hierarchy, making it easier to paste XML data into LLM prompts.

## Usage

```bash
python3 src/xml2llm.py <path_to_xml_file>
```

## Example

**Input (sample.xml):**
```xml
<library>
    <book id="1">
        <title>The Great Gatsby</title>
        <author>F. Scott Fitzgerald</author>
    </book>
</library>
```

**Output:**
```json
{
  "library": {
    "book": {
      "@id": "1",
      "title": "The Great Gatsby",
      "author": "F. Scott Fitzgerald"
    }
  }
}
```

## Features

- Converts XML tags to JSON keys.
- Converts XML attributes to keys prefixed with `@`.
- Handles text content directly as value if no attributes/children exist.
- Uses `#text` key for text content if attributes exist.
- Automatically handles lists of elements with the same tag.

## Limitations

- **Mixed Content**: The tool is designed for data-centric XML. Mixed content (text interspersed with tags, e.g., `<p>Hello <b>World</b></p>`) may result in loss of "tail" text (text after a child tag).
