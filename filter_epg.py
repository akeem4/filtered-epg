import urllib.request
import gzip
import xml.etree.ElementTree as ET
import io

SOURCE = "https://epgshare01.online/epgshare01/epg_ripper_AU1.xml.gz"

request = urllib.request.Request(
    SOURCE,
    headers={"User-Agent": "Mozilla/5.0"}
)

with urllib.request.urlopen(request, timeout=120) as response:
    compressed_data = response.read()

xml_data = gzip.decompress(compressed_data)

root = ET.parse(io.BytesIO(xml_data)).getroot()

def clean(value):
    if value:
        return value.replace("(?)", "")
    return value

for element in root.iter():
    element.text = clean(element.text)
    element.tail = clean(element.tail)

    for attribute in element.attrib:
        element.attrib[attribute] = clean(element.attrib[attribute])

ET.ElementTree(root).write(
    "epg.xml",
    encoding="utf-8",
    xml_declaration=True
)
