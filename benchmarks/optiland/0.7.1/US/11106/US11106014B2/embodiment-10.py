"""US11106014B2/embodiment-10: miniature camera lens, 9 elements, 6.77 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.77 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.671, None),  # 1: stop
    (2.606, 0.953, (1.544, 56)),
    (14.896, 0.09, None),
    (-191.205, 0.295, (1.639, 23.5)),
    (8.68, 0.336, None),  # 5
    (INF, 0.109, None),
    (14.122, 0.346, (1.66, 20.4)),
    (13.283, 0.03, None),
    (INF, 0.112, None),
    (-113.524, 0.162, (1.562, 44.6)),  # 10
    (-27.714, 0.059, None),
    (-27.742, 0.497, (1.544, 56)),
    (-7.004, 0.05, None),
    (-5.954, 0.2, (1.656, 21.3)),
    (-8.719, 0.623, None),  # 15
    (8.171, 0.475, (1.566, 37.4)),
    (7.262, 0.47, None),
    (4.133, 0.802, (1.544, 56)),
    (13.005, 0.927, None),
    (-3.098, 0.627, (1.534, 55.9)),  # 20
    (19.115, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.322, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-5.8335, 4.1957e-02, -1.1156e-02, 4.2807e-03, -9.9664e-04, 5.9102e-07, 5.6124e-05, -1.0931e-05, 0.0, 0.0),
    3: (-1.8009, -2.0892e-02, 1.9478e-02, -1.0322e-02, 3.2815e-03, -5.1617e-04, 1.7842e-05, 0.0, 0.0, 0.0),
    4: (-99.0, -1.5358e-02, 3.2786e-02, -1.9684e-02, 7.0917e-03, -1.2287e-03, 8.6352e-05, 0.0, 0.0, 0.0),
    5: (0.0, 6.328e-04, 2.3567e-02, -1.5879e-02, 5.6862e-03, -1.6412e-05, -5.5335e-04, 1.3584e-04, 0.0, 0.0),
    7: (-22.237, -3.2919e-02, 5.1051e-03, -7.1398e-03, 5.6939e-03, -3.5659e-03, 1.3419e-03, -1.9579e-04, 0.0, 0.0),
    8: (0.0, -3.9698e-02, 1.2582e-02, -1.6036e-02, 1.2009e-02, -5.578e-03, 1.876e-03, -3.4817e-04, 2.1563e-05, 0.0),
    10: (-99.0, -2.2088e-02, -1.2024e-02, 3.2056e-02, -3.5733e-02, 2.1839e-02, -7.1755e-03, 1.2106e-03, -8.2977e-05, 0.0),
    11: (99.0, 6.0287e-03, -3.1346e-02, 4.7082e-02, -3.3122e-02, 1.1843e-02, -1.8877e-03, 2.4637e-05, 1.8118e-05, 0.0),
    12: (-99.0, 8.6006e-03, -2.2396e-02, 2.2738e-02, -8.8755e-03, -6.5449e-04, 1.5665e-03, -4.4202e-04, 4.0421e-05, 0.0),
    13: (0.0, -6.4391e-03, -3.0388e-02, 4.2846e-02, -3.4605e-02, 1.6448e-02, -4.4944e-03, 6.575e-04, -3.9662e-05, 0.0),
    14: (0.15174, 1.1971e-02, -3.8362e-02, 5.6821e-02, -4.6242e-02, 2.1304e-02, -5.5382e-03, 7.5952e-04, -4.2842e-05, 0.0),
    15: (0.91099, 3.2101e-03, -8.9383e-03, 1.4315e-02, -1.1243e-02, 4.7056e-03, -1.0868e-03, 1.3158e-04, -6.5615e-06, 0.0),
    16: (8.7611, -4.3386e-02, 1.9658e-02, -1.4126e-02, 7.348e-03, -2.7294e-03, 6.6098e-04, -9.8746e-05, 8.3248e-06, -3.0312e-07),
    17: (0.0, -6.8002e-02, 3.4873e-02, -1.9515e-02, 8.0036e-03, -2.2629e-03, 4.128e-04, -4.5262e-05, 2.6948e-06, -6.688e-08),
    18: (-0.061777, -4.6375e-02, 1.1617e-02, -4.4328e-03, 1.3032e-03, -2.7821e-04, 3.7916e-05, -3.0011e-06, 1.2518e-07, -2.131e-09),
    19: (0.0, -8.1075e-03, -1.5923e-03, 6.201e-04, -1.121e-04, 1.0426e-05, -3.5675e-07, -1.305e-08, 1.3303e-09, -2.7877e-11),
    20: (-0.93505, -4.8401e-04, -4.4198e-03, 1.7313e-03, -2.5916e-04, 2.1345e-05, -1.0613e-06, 3.1967e-08, -5.4062e-10, 3.9607e-12),
    21: (0.0, -4.8266e-03, -1.4963e-03, 4.8858e-04, -7.0133e-05, 5.8384e-06, -2.967e-07, 9.0583e-09, -1.5242e-10, 1.0849e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16, 8: 18, 9: 20}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106014B2/embodiment-10")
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
