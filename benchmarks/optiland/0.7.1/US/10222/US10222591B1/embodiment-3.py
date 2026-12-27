"""US10222591B1/embodiment-3: miniature camera lens, 7 elements, 3.89 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.89 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (6.775, 0.22, (1.6613, 20.37)),
    (2.903, 0.05, None),
    (2.182, 0.534, (1.8062, 40.91)),
    (17.37, 0.345, None),  # 5
    (-12.109, 0.326, (1.9229, 20.88)),
    (-6.54, 0.316, None),
    (-11.991, 0.558, (1.6713, 19.24)),
    (4.048, 0.118, None),
    (-10.335, 1.041, (1.5352, 56.12)),  # 10
    (-0.958, 0.03, None),
    (20.449, 0.277, (1.5352, 56.12)),
    (5.651, 0.117, None),
    (2.764, 0.359, (1.5352, 56.12)),
    (0.957, 0.874, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.9396, -3.6919e-02, -2.1097e-02, 4.8711e-03, -4.4855e-03, 9.5701e-03, -5.1917e-03, 0.0),
    3: (-4.8821, -6.5205e-02, -2.9047e-02, 1.0884e-02, 1.1482e-02, 4.5122e-04, -6.9325e-03, 0.0),
    4: (-1.2345, -4.5484e-02, -5.6154e-04, -3.3733e-03, 1.6638e-03, 3.03e-03, 1.9325e-03, -5.4375e-03),
    5: (0.0, -4.2891e-02, -6.2225e-03, -7.194e-03, 7.2361e-03, 2.2284e-03, -4.07e-03, -3.2968e-04),
    6: (89.446, 8.2248e-04, -1.7337e-02, 5.7609e-03, 2.3492e-03, -6.2018e-04, 1.4119e-04, -2.4023e-04),
    7: (-37.577, -5.4367e-03, -4.8766e-03, -7.0386e-03, 4.9887e-04, -2.7921e-03, -1.2668e-03, 1.0977e-03),
    8: (0.0, -1.5188e-01, 2.7009e-02, -2.7148e-02, 7.909e-03, -1.2786e-03, -5.3628e-03, 3.6052e-03),
    9: (-44.926, -7.7384e-02, 1.3821e-02, 2.6439e-03, -1.3774e-03, 4.3158e-04, 4.7161e-05, -1.2537e-05),
    10: (22.048, -2.4604e-02, 2.613e-02, -5.0637e-03, 8.8623e-04, -3.5964e-05, -1.1826e-04, 3.4838e-05),
    11: (-3.2044, -7.5189e-02, 2.4876e-02, -7.9244e-04, -8.5842e-05, 2.4135e-05, 1.1988e-06, 6.3762e-06),
    12: (-37.997, -2.318e-02, 2.5958e-04, -1.667e-05, 1.3353e-05, 1.3357e-05, -4.5888e-07, -4.2597e-07),
    13: (-4.9758, -1.0465e-03, -1.4021e-04, -3.7116e-05, 1.9049e-06, 5.4651e-07, -1.3563e-08, -7.7901e-09),
    14: (-7.136, -8.0195e-03, -7.3477e-05, 8.0747e-05, 1.9197e-06, -1.032e-07, -7.1827e-09, 0.0),
    15: (-4.5875, -2.1135e-02, 2.9796e-03, -2.8749e-04, 2.0333e-06, 5.259e-07, 4.438e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10222591B1/embodiment-3")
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
