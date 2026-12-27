"""US11099358B2/embodiment-4: wide-angle lens, 6 elements, 2.24 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.24 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.37, 0.257, (1.582, 30.2)),  # 1
    (3.875, 0.321, None),
    (INF, 0.042, None),  # 3: stop
    (-31.097, 0.684, (1.545, 56.1)),
    (-1.129, 0.015, None),  # 5
    (INF, 0.055, None),
    (3.078, 0.214, (1.639, 23.5)),
    (1.355, 0.159, None),
    (9.524, 1.545, (1.545, 56.1)),
    (-0.851, 0.04, None),  # 10
    (7.485, 0.214, (1.65, 21.5)),
    (3.27, 0.335, None),
    (-18.453, 0.23, (1.582, 30.2)),
    (1.084, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.142, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (21.774, 3.6464e-01, -3.6719e-01, 8.0671e-01, -1.1491e+00, 1.0536e+00, -4.291e-01, 0.0, 0.0, 0.0),
    2: (6.2448, 5.3204e-01, 4.7436e-02, -1.0631e+00, 5.1729e+00, -4.6228e+00, 5.4786e-01, -3.4646e-15, 0.0, 0.0),
    4: (-20.058, -2.8475e-02, -9.9373e-02, -1.0696e-01, -8.6371e-01, -8.7391e-11, 0.0, 0.0, 0.0, 0.0),
    5: (-1.4266, -1.0727e-02, -2.3147e-01, -3.3235e-01, 6.9569e-01, -8.0398e-01, 3.1247e-04, 0.0, 0.0, 0.0),
    7: (-14.072, -3.3921e-01, 7.0678e-01, -1.8382e+00, 3.0299e+00, -2.97e+00, 1.2539e+00, -2.2621e-12, 0.0, 0.0),
    8: (-4.5187, -3.6941e-01, 8.6355e-01, -1.5974e+00, 1.8494e+00, -1.2364e+00, 3.4867e-01, 1.7405e-05, 0.0, 0.0),
    9: (39.603, 4.8561e-02, 3.9365e-02, -1.4572e-01, 2.3568e-01, -2.1624e-01, 9.5762e-02, -1.5742e-02, 0.0, 0.0),
    10: (-1.3573, 2.1403e-01, -6.3246e-02, -1.8746e-01, 2.5574e-01, -1.5519e-01, 5.3457e-02, -8.0528e-03, 0.0, 0.0),
    11: (-90.475, -6.2349e-01, 1.8254e+00, -2.5582e+00, 2.0147e+00, -9.6366e-01, 2.5709e-01, -2.9902e-02, 0.0, 0.0),
    12: (-49.671, -6.3276e-01, 1.6941e+00, -2.0709e+00, 1.4508e+00, -6.3842e-01, 1.8017e-01, -3.1688e-02, 3.161e-03, -1.3653e-04),
    13: (42.97, -8.6997e-02, -4.7631e-02, 9.2921e-02, -5.0978e-02, 1.4769e-02, -2.4389e-03, 2.171e-04, -8.103e-06, 0.0),
    14: (-0.87403, -3.8844e-01, 2.1871e-01, -9.763e-02, 2.7945e-02, -4.5984e-03, 3.1311e-04, 1.6813e-05, -3.8523e-06, 1.6205e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099358B2/embodiment-4")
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
