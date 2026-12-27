"""US10895716B2/embodiment-4: wide-angle lens, 6 elements, 2.24 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 2.24 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, None),  # 1
    (-1.242, 0.304, (1.641, 19.4)),
    (-2.025, 0.322, None),
    (INF, -0.052, None),  # 4: stop
    (1.905, 0.751, (1.535, 56)),  # 5
    (-2.597, 0.03, None),
    (INF, 0.069, None),
    (-7.386, 0.23, (1.641, 19.4)),
    (-19.299, 0.124, None),
    (3.573, 0.39, (1.641, 19.4)),  # 10
    (7.225, 0.225, None),
    (-8.506, 0.3, (1.641, 19.4)),
    (-1.156, 0.275, None),
    (-3.029, 0.23, (1.641, 19.4)),
    (1.36, 0.326, None),  # 15
    (INF, 0.3, (1.508, 64.2)),
    (INF, 0.366, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 6.9657e-01, -6.6311e-01, 6.0409e-01, -3.1859e-01, 8.4231e-02, 0.0, 0.0),
    3: (0.0, 7.6575e-01, -7.9021e-01, 1.175e+00, -1.2754e+00, 8.2937e-01, 0.0, 0.0),
    5: (0.0, 1.0894e-01, -4.1029e-01, 8.0629e-02, 4.4357e-01, -6.6268e-01, 0.0, 0.0),
    6: (0.0, -2.1213e-01, 6.9351e-02, -1.5969e-01, 2.3814e-01, -2.2e-01, 0.0, 0.0),
    8: (0.0, -5.3546e-04, 1.0137e-01, -5.5757e-01, 1.1155e+00, -6.8658e-01, 0.0, 0.0),
    9: (0.0, -4.3717e-02, 4.3364e-01, -1.6497e+00, 2.4997e+00, -1.3236e+00, 0.0, 0.0),
    10: (0.0, -3.2014e-01, 5.1927e-01, -1.293e+00, 1.0156e+00, 3.5113e-01, -5.8375e-01, 0.0),
    11: (0.0, -3.1953e-01, -5.2277e-02, 4.7187e-01, -2.5558e+00, 5.1018e+00, -4.3433e+00, 1.3578e+00),
    12: (34.678, -5.7952e-02, -3.5674e-01, 1.3212e+00, -2.8371e+00, 3.2572e+00, -1.6368e+00, 0.0),
    13: (0.0, 4.9938e-01, -7.4864e-01, 1.9092e+00, -1.8817e+00, 8.0294e-01, -1.0513e-01, 0.0),
    14: (0.0, -2.5853e-01, -1.9369e-01, 1.1784e+00, -1.8529e+00, 1.3329e+00, -3.4873e-01, 0.0),
    15: (-0.32705, -7.6238e-01, 1.0094e+00, -1.1523e+00, 9.0593e-01, -4.6369e-01, 1.3675e-01, -1.7725e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895716B2/embodiment-4")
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
