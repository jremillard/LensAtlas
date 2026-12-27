"""US10656383B2/embodiment-3: wide-angle lens, 6 elements, 2.71 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.71 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.571, 0.357, (1.584, 28.2)),  # 1
    (-3.536, 0.03, None),
    (1.742, 0.338, (1.634, 23.8)),
    (1.798, 0.216, None),
    (INF, 0.093, None),  # 5: stop
    (17.645, 0.755, (1.544, 56)),
    (-1.805, 0.268, None),
    (-2.628, 0.363, (1.66, 20.4)),
    (29.88, 0.155, None),
    (30.591, 1.326, (1.544, 56)),  # 10
    (-0.805, 0.03, None),
    (2.386, 0.502, (1.544, 56)),
    (0.612, 0.73, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.213, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-29.793, 1.1654e-01, -8.3571e-02, 5.71e-02, -2.3403e-02, 5.2354e-03, -5.0977e-04, 0.0),
    2: (-67.989, 9.4912e-02, -7.7272e-02, 8.2441e-02, -5.3583e-02, 1.6955e-02, -2.0899e-03, 0.0),
    3: (-0.82477, -2.729e-02, -1.6979e-01, 4.1379e-01, -5.3006e-01, 3.2904e-01, -6.7121e-02, 0.0),
    4: (-2.0355, -1.2079e-01, 4.4229e-01, -1.4558e+00, 4.0083e+00, -6.2109e+00, 4.2203e+00, 0.0),
    6: (90.0, -5.868e-02, 2.1755e-01, -1.271e+00, 3.1694e+00, -4.3063e+00, 2.2617e+00, 0.0),
    7: (-0.21601, -1.6004e-01, -1.2191e-01, 5.765e-01, -1.3667e+00, 1.5789e+00, -9.0174e-01, 1.6589e-01),
    8: (3.4586, -4.1038e-01, 4.2581e-01, -7.6348e-01, 1.1437e+00, -7.281e-01, 1.918e-01, -1.2502e-02),
    9: (-90.0, -2.8957e-01, 3.2277e-01, -3.9586e-01, 3.3909e-01, -1.4775e-01, 3.0452e-02, -2.2467e-03),
    10: (-87.976, -3.4243e-02, 5.7107e-02, -1.044e-01, 8.5837e-02, -3.3587e-02, 6.4097e-03, -4.8528e-04),
    11: (-4.0731, -1.3994e-01, 1.3096e-01, -7.5723e-02, 2.3742e-02, -2.9479e-03, -4.6856e-06, 1.6681e-05),
    12: (-9.1757, -1.297e-01, 7.813e-02, -5.6266e-02, 2.6401e-02, -6.8175e-03, 8.9492e-04, -4.6673e-05),
    13: (-3.6725, -5.385e-02, 1.6658e-02, -4.2912e-03, 8.0007e-04, -9.7948e-05, 6.7245e-06, -1.9305e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656383B2/embodiment-3")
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
