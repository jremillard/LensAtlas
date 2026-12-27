"""US10073248B2/embodiment-8: wide-angle lens, 6 elements, 2.27 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.27 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.0, 0.673, (1.544, 56)),  # 1
    (2.724, 0.458, None),
    (INF, 0.027, None),  # 3: stop
    (-42.459, 0.21, (1.639, 23.3)),
    (122.022, 0.108, None),  # 5
    (-5.579, 0.65, (1.544, 56)),
    (-1.503, 0.03, None),
    (3.5, 1.185, (1.544, 56)),
    (-1.144, 0.092, None),
    (-1.056, 0.335, (1.639, 23.3)),  # 10
    (-3.163, 1.071, None),
    (1.742, 0.399, (1.639, 23.3)),
    (1.256, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.188, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-46.816, 1.569e-01, -9.6174e-02, 7.292e-02, -3.776e-02, 1.2407e-02, -1.8895e-03, 0.0),
    2: (-12.731, 4.3043e-01, 1.8588e-02, -7.9239e-01, 2.7926e+00, -2.5621e+00, 0.0, 0.0),
    4: (-10.079, 7.8179e-02, -2.1677e-01, -5.2138e-01, -2.0602e-01, 0.0, 0.0, 0.0),
    5: (91.922, 2.1229e-01, 1.1627e-01, -1.4475e+00, 2.1573e+00, -1.3624e+00, 0.0, 0.0),
    6: (-90.0, 4.7441e-02, 2.7959e-01, -3.3022e-01, 1.2461e-01, 2.3031e-02, 0.0, 0.0),
    7: (-0.51338, -1.465e-01, 5.1975e-02, 9.1738e-02, -2.5074e-01, 2.2217e-01, 0.0, 0.0),
    8: (-8.6851, -4.2194e-02, 9.7518e-02, -1.1156e-01, 6.1521e-02, -1.2532e-02, 0.0, 0.0),
    9: (-0.50667, 4.1136e-01, -5.6652e-01, 4.2302e-01, -1.6318e-01, 2.987e-02, 0.0, 0.0),
    10: (-2.9673, 2.1689e-01, -3.3425e-01, 2.6614e-01, -1.522e-01, 5.9676e-02, -1.0313e-02, 0.0),
    11: (-1.8174, 3.7993e-02, 9.5318e-02, -5.9917e-02, 4.5946e-03, 1.0187e-02, -4.549e-03, 6.0313e-04),
    12: (-23.954, 2.7413e-02, -5.4917e-01, 6.2523e-01, -3.9032e-01, 1.3884e-01, -2.5491e-02, 1.8654e-03),
    13: (-1.27, -2.8479e-01, 1.0662e-01, -1.5683e-02, -4.5451e-03, 2.2536e-03, -3.5017e-04, 1.9665e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073248B2/embodiment-8")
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
