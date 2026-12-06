"""Concentration of an equity fund from an SEC N-PORT filing (HHI).

Usage: python hhi_concentration.py path/to/primary_doc.xml
"""

import sys
import xml.etree.ElementTree as ET

NS = {"n": "http://www.sec.gov/edgar/nport"}
root = ET.parse(sys.argv[1]).getroot()

# Keep common-equity positions (EC) and read their portfolio weights
weights = [
    float(sec.findtext("n:pctVal", namespaces=NS))
    for sec in root.iter("{http://www.sec.gov/edgar/nport}invstOrSec")
    if sec.findtext("n:assetCat", namespaces=NS) == "EC"
]

# Rescale so equity weights sum to 1
total = sum(weights)
weights = [w / total for w in weights]

hhi = sum(w ** 2 for w in weights)  # sum of squared weights
print(f"Positions: {len(weights)}")
print(f"HHI: {hhi:.6f}")
print(f"Effective number of holdings: {1 / hhi:.1f}")
