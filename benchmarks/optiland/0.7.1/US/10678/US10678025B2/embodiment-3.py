"""US10678025B2/embodiment-3: wide-angle lens, 7 elements, 3.16 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.16 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (-49.325, 0.558, (1.534, 55.9)),  # 1
    (-10.382, 0.177, None),
    (1.755, 0.234, (1.669, 19.5)),
    (1.558, 0.235, None),
    (INF, 0.045, None),  # 5: stop
    (53.419, 0.81, (1.54, 59.7)),
    (-1.453, 0.03, None),
    (4.45, 0.271, (1.66, 20.4)),
    (2.357, 0.583, None),
    (-1.924, 0.706, (1.544, 56)),  # 10
    (-0.846, 0.03, None),
    (-3.794, 0.394, (1.634, 23.8)),
    (-24.446, 0.112, None),
    (1.974, 0.43, (1.544, 56)),
    (0.837, 0.55, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.368, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (20.0, 3.3738e-02, -1.296e-02, 4.0308e-03, -1.0065e-03, 1.2818e-04, -6.2496e-06, 0.0),
    2: (-38.715, 1.4858e-02, -7.6377e-03, 1.5201e-03, -1.9485e-04, 1.13e-05, 0.0, 0.0),
    3: (-7.069, -1.1324e-02, -1.5783e-01, 1.3132e-01, -1.098e-02, -6.1983e-03, 0.0, 0.0),
    4: (-5.1105, -1.3987e-02, -1.124e-01, 6.6394e-02, 8.9283e-02, 0.0, 0.0, 0.0),
    6: (-38.715, -7.2828e-02, -3.3601e-03, -1.6633e-01, 2.5881e-02, 0.0, 0.0, 0.0),
    7: (-0.9347, -5.367e-02, 2.7671e-02, -2.2267e-01, 2.7489e-01, -1.5725e-01, 0.0, 0.0),
    8: (-2.4926, -1.2255e-01, 1.3388e-01, -1.5527e-01, 1.29e-01, -5.9155e-02, 1.1076e-02, 0.0),
    9: (-9.2478, -6.7612e-02, 9.1266e-02, -8.6679e-02, 5.2329e-02, -1.7163e-02, 2.3952e-03, 0.0),
    10: (-3.2095, -1.2943e-01, 1.1902e-01, -6.713e-02, 8.1411e-02, -5.7365e-02, 1.8801e-02, -2.3718e-03),
    11: (-3.7826, -2.4191e-01, 3.4385e-01, -3.5096e-01, 2.2176e-01, -6.865e-02, 8.6083e-03, -1.6689e-04),
    12: (1.8923, 2.2639e-01, -1.1808e-01, 6.1122e-03, 2.2085e-02, -1.1499e-02, 2.4407e-03, -1.9477e-04),
    13: (-38.715, 1.5239e-01, -1.1226e-01, 4.2195e-02, -1.0017e-02, 1.4031e-03, -9.9111e-05, 2.2598e-06),
    14: (-7.3601, -6.8036e-02, -1.1967e-03, 4.8684e-03, -4.2592e-04, -1.3749e-04, 2.7045e-05, -1.3639e-06),
    15: (-4.1385, -7.55e-02, 2.7808e-02, -8.9527e-03, 1.9838e-03, -2.562e-04, 1.724e-05, -4.69e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10678025B2/embodiment-3")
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
