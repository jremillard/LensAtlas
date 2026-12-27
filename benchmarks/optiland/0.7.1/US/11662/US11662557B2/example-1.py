"""US11662557B2/example-1: miniature camera lens, 5 elements, 4.46 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.46 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.0723, 0.8362, (1.633, 20.4)),  # 1
    (3.7036, 0.2463, None),
    (INF, 0.1397, None),  # 3: stop
    (2.2093, 0.6501, (1.633, 20.4)),
    (2.8387, 0.9485, None),  # 5
    (-200.0, 1.0362, (1.633, 20.4)),
    (-5.1806, 0.5204, None),
    (-1.1962, 0.376, (1.633, 20.4)),
    (-1.355, 0.03, None),
    (2.0104, 0.9921, (1.633, 20.4)),  # 10
    (1.7329, 0.705, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.3096, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.535, 1.1168e-03, 3.374e-04, 2.844e-04, -2.1195e-04, 4.1465e-05, -3.986e-06, 0.0, 0.0, 0.0),
    2: (-8.9534, -1.622e-02, 3.406e-03, -9.7622e-04, 1.2158e-04, -8.2001e-06, 0.0, 0.0, 0.0, 0.0),
    4: (-8.6835, 5.1992e-02, -5.495e-02, 3.1673e-02, -1.6078e-02, 6.2959e-03, -1.6593e-03, 2.6031e-04, -1.8368e-05, 0.0),
    5: (0.2239, -1.9097e-02, -7.1019e-03, -7.0904e-03, 7.2856e-03, -3.6044e-03, 1.0313e-03, -1.4852e-04, 4.8645e-06, 6.2952e-07),
    6: (-99.0, -2.7537e-02, 8.403e-03, -2.8585e-02, 3.0589e-02, -2.1035e-02, 8.2694e-03, -1.6439e-03, 1.2804e-04, 0.0),
    7: (0.0, -2.6367e-02, 7.0696e-03, -1.6918e-02, 1.8043e-02, -1.1804e-02, 4.826e-03, -1.1346e-03, 1.3809e-04, -6.7212e-06),
    8: (-1.0, 1.5854e-01, -1.7083e-01, 1.2763e-01, -6.4227e-02, 2.2641e-02, -5.2112e-03, 6.977e-04, -4.5636e-05, 9.3328e-07),
    9: (-0.9508, 3.2381e-02, 1.5469e-02, -4.2799e-02, 3.9575e-02, -1.9875e-02, 6.1096e-03, -1.161e-03, 1.25e-04, -5.7634e-06),
    10: (-9.5019, -6.1501e-03, -1.5633e-03, -8.9398e-04, 7.1611e-04, -2.1847e-04, 4.0141e-05, -4.4438e-06, 2.6802e-07, -6.7271e-09),
    11: (-1.2024, -9.7926e-02, 5.1276e-02, -2.3467e-02, 7.7303e-03, -1.74e-03, 2.5951e-04, -2.4467e-05, 1.3178e-06, -3.0814e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11662557B2/example-1")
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
