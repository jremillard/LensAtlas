"""US9753249B2/table-18: miniature camera lens, 6 elements, 5.68 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.68 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (-10.521, 0.75, (1.544, 56)),  # 1
    (8.632, 0.943, None),
    (166.405, 1.158, (1.544, 56)),
    (-11.997, 5.298, None),
    (INF, -0.154, None),  # 5: stop
    (7.654, 1.196, (1.544, 56)),
    (11.61, 0.281, None),
    (-9.999, 1.252, (1.544, 56)),
    (-7.153, 0.1, None),
    (4.176, 2.307, (1.544, 56)),  # 10
    (-6.732, 0.112, None),
    (46.79, 1.519, (1.66, 20.4)),
    (3.578, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 3.242, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-14.76, 9.8043e-04, 1.399e-06, 0.0),
    2: (2.584, -2.1692e-04, -5.1302e-05, 0.0),
    3: (-16.0, -2.1145e-04, 1.9655e-05, 0.0),
    4: (-6.6098, 2.1628e-03, 5.1845e-05, 4.7575e-06),
    6: (-13.243, -3.2873e-04, -3.2844e-04, -2.1862e-05),
    7: (-64.729, -4.8061e-03, 6.346e-05, -6.646e-06),
    8: (-14.914, 2.576e-03, 2.4844e-04, 0.0),
    9: (-4.1609, 9.9053e-04, 1.2523e-04, 0.0),
    10: (-3.6384, -9.1707e-04, -2.2201e-04, 0.0),
    11: (-0.60449, -7.6337e-04, -5.7438e-05, 0.0),
    12: (-58.0, -1.8617e-03, 2.2887e-05, 0.0),
    13: (0.14469, -1.8759e-03, -2.1376e-04, -2.1452e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753249B2/table-18")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
