"""US8717687B2/embodiment-1: miniature camera lens, 5 elements, 2.8 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.8 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.133, None),  # 1: stop
    (2.09886, 0.524, (1.544, 55.9)),
    (-13.4082, 0.148, None),
    (20.0546, 0.2, (1.65, 21.4)),
    (2.64173, 0.137, None),  # 5
    (INF, 0.14, None),
    (3.2877, 0.423, (1.544, 55.9)),
    (14.2161, 0.417, None),
    (-5.0322, 0.515, (1.544, 55.9)),
    (-0.74655, 0.05, None),  # 10
    (9.574, 0.507, (1.535, 56.3)),
    (0.73894, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.203, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.702567, -3.81991e-02, 1.34996e-01, -4.83029e-01, 6.21826e-01, -3.10456e-01, -1.02488e-01, 6.28554e-04),
    3: (-1.0, -2.90601e-02, -1.09782e-01, 1.60527e-01, -5.45986e-01, 7.49167e-01, -8.6114e-01, 4.67258e-01),
    4: (-99.0, -2.27976e-01, 1.69501e-01, -4.6561e-01, 8.67244e-01, -1.4975e+00, 9.04231e-01, 4.66018e-03),
    5: (-11.2918, -1.75541e-01, 2.15663e-01, -3.39725e-01, 2.02053e-01, -4.34034e-02, -5.12935e-02, 2.93487e-02),
    7: (-90.0, 1.04463e-01, -2.90306e-01, 2.02571e-01, -2.1792e-02, -8.47183e-02, -1.33587e-02, 3.16407e-02),
    8: (-1.0, -2.06682e-01, 4.51433e-01, -7.90409e-01, 5.21742e-01, -3.53112e-03, -1.95163e-01, 8.0023e-02),
    9: (2.75272, -3.06863e-01, 5.97863e-01, -5.18581e-01, 2.06405e-01, -3.74158e-02, -1.28197e-02, 7.75127e-03),
    10: (-3.65416, -2.15319e-01, 2.3502e-01, -2.6366e-02, -3.77783e-02, 6.61939e-03, 4.49075e-04, 7.33084e-04),
    11: (-1.0, 1.4996e-02, -8.32923e-02, 4.87555e-02, -1.36623e-02, 3.29401e-03, -9.80409e-04, 1.44766e-04),
    12: (-4.59421, -6.42424e-02, 2.44421e-02, -8.92987e-03, 2.19155e-03, -3.36898e-04, 2.21205e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717687B2/embodiment-1")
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
