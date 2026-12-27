"""US10795119B2/embodiment-7: wide-angle lens, 6 elements, 2.08 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.08 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-50.0, 0.458, (1.515, 56.4)),  # 1
    (1.868, 0.397, None),
    (INF, 0.026, None),  # 3: stop
    (4.121, 0.901, (1.545, 56.1)),
    (-1.354, 0.172, None),  # 5
    (170.279, 0.23, (1.66, 20.4)),
    (3.26, 0.129, None),
    (4.558, 0.66, (1.544, 56)),
    (1.458, 0.13, None),
    (2.083, 0.967, (1.544, 56)),  # 10
    (-1.047, 0.1, None),
    (1.49, 0.437, (1.669, 19.5)),
    (0.754, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.667, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0, 2.2832e-01, -1.9085e-01, 1.8493e-01, -1.3671e-01, 7.0115e-02, -2.1805e-02, 2.7566e-03, 0.0, 0.0),
    2: (4.4718, 4.0992e-01, -2.3756e-01, 5.3488e-01, 1.2594e+00, -3.4355e+00, 5.2538e+00, 0.0, 0.0, 0.0),
    4: (10.095, 1.9745e-03, -4.9075e-02, -1.9681e-01, 7.4449e-01, -1.5632e+00, 7.543e-01, 0.0, 0.0, 0.0),
    5: (0.80542, -4.9152e-02, -4.2212e-01, 1.7633e+00, -3.4291e+00, 3.4209e+00, -1.3738e+00, 0.0, 0.0, 0.0),
    6: (90.0, -1.4541e-01, -6.6673e-01, 1.5277e+00, -1.6631e+00, 7.1284e-01, -2.7923e-02, 0.0, 0.0, 0.0),
    7: (-1.0, -1.9015e-01, -7.9619e-03, 6.6811e-02, 5.6613e-02, -9.0122e-02, 2.8368e-02, 0.0, 0.0, 0.0),
    8: (-36.888, -4.0823e-01, 9.8285e-01, -1.7293e+00, 1.9155e+00, -1.2139e+00, 4.0537e-01, -5.5779e-02, 0.0, 0.0),
    9: (-21.011, -1.2159e-01, -5.8808e-02, 1.363e-01, -1.9918e-01, 1.1771e-01, -2.8356e-02, 2.3648e-03, 0.0, 0.0),
    10: (-46.39, 1.0886e-01, -2.7271e-01, 2.5455e-01, -1.587e-01, 4.0562e-02, -4.0047e-04, -7.6613e-04, 0.0, 0.0),
    11: (-1.1419, 2.346e-01, -4.0892e-01, 5.8033e-01, -6.206e-01, 4.8221e-01, -2.5258e-01, 8.1542e-02, -1.4413e-02, 1.06e-03),
    12: (-4.7404, 3.1337e-03, -4.6098e-01, 5.1408e-01, -2.7775e-01, 8.4208e-02, -1.4889e-02, 1.5103e-03, -8.1048e-05, 1.7777e-06),
    13: (-1.0745, -5.7309e-01, 3.3223e-01, -1.2433e-01, 3.1139e-02, -5.3632e-03, 6.3368e-04, -4.9231e-05, 2.244e-06, -4.4433e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795119B2/embodiment-7")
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
