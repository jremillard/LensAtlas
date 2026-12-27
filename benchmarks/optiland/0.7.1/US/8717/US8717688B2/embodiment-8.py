"""US8717688B2/embodiment-8: miniature camera lens, 5 elements, 3.87 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.87 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.172, None),  # 1: stop
    (1.417, 0.461, (1.544, 55.9)),
    (7.959, 0.179, None),
    (-11.654, 0.24, (1.65, 21.4)),
    (6.682, 0.225, None),  # 5
    (4.104, 0.308, (1.544, 55.9)),
    (-36.937, 0.398, None),
    (-0.913, 0.28, (1.64, 23.3)),
    (-1.111, 0.191, None),
    (3.192, 1.144, (1.544, 55.9)),  # 10
    (1.913, 0.6, None),
    (INF, 0.11, (1.514, 56.5)),
    (INF, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.31319, -1.0872e-02, -1.7654e-02, -1.0489e-01, 4.133e-02, -1.7054e-01, 4.4995e-03, 0.0),
    3: (-10.613, -1.138e-01, -8.258e-02, 2.7205e-02, -9.3063e-02, 4.1835e-02, -2.6189e-03, 0.0),
    4: (-70.253, -1.5648e-01, 3.9632e-01, -3.02e-01, 2.7603e-01, -2.4362e-03, -6.3286e-02, 0.0),
    5: (16.474, -1.8076e-01, 5.2734e-01, -3.0963e-01, 2.2902e-01, -3.3467e-03, 2.9986e-03, 0.0),
    6: (-70.193, -1.5993e-01, -1.8602e-01, 2.3915e-01, 2.7271e-02, -2.283e-01, 3.0665e-01, -1.5454e-01),
    7: (-88.294, -8.1641e-02, -1.9529e-01, 1.8735e-01, 4.1808e-03, -2.1235e-02, -6.1617e-03, 0.0),
    8: (-2.7177, 1.2769e-01, -4.0598e-01, 4.3522e-01, -1.5476e-01, -2.2101e-02, 1.7729e-04, -3.8484e-03),
    9: (-0.59606, 1.7389e-01, -1.1521e-01, 4.9008e-02, 5.4943e-02, -2.5561e-02, -2.7211e-02, 1.4857e-02),
    10: (-44.582, -1.4602e-01, 4.5465e-02, -1.5645e-02, 2.7496e-03, 8.6615e-04, -5.5623e-05, -5.2443e-05),
    11: (-10.179, -5.821e-02, 1.9339e-02, -6.5404e-03, 1.3437e-03, -1.5334e-04, 7.1688e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717688B2/embodiment-8")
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
