"""US10928608B2/embodiment-1: wide-angle lens, 6 elements, 3.68 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.68 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.632, 0.42, (1.559, 40.4)),  # 1
    (5.388, 0.145, None),
    (INF, 0.258, None),  # 3: stop
    (-7.598, 0.504, (1.544, 56)),
    (-2.166, -0.22, None),  # 5
    (INF, 0.25, None),
    (10.13, 0.237, (1.669, 19.4)),
    (3.502, 0.32, None),
    (-27.02, 0.531, (1.582, 30.2)),
    (9.85, 0.346, None),  # 10
    (-5.994, 1.43, (1.544, 56)),
    (-0.958, 0.03, None),
    (2.591, 0.678, (1.582, 30.2)),
    (0.808, 1.2, None),
    (INF, 0.08, (1.517, 64.2)),  # 15
    (INF, 0.184, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.0061, 8.3525e-03, -9.6623e-03, 8.508e-03, -2.1381e-02, 1.2932e-02, -2.3098e-03, 0.0, 0.0, 0.0),
    2: (9.1395, -2.2556e-02, -2.0329e-02, 4.119e-03, -2.4482e-02, 3.9256e-02, -1.6138e-02, 0.0, 0.0, 0.0),
    4: (-33.565, -6.002e-02, 1.6666e-03, -1.2324e-01, 2.2076e-01, -2.4981e-01, 9.7231e-02, 0.0, 0.0, 0.0),
    5: (0.22892, -2.9691e-02, -9.5121e-02, 1.233e-01, -1.563e-01, 1.0505e-01, -3.9811e-02, 0.0, 0.0, 0.0),
    7: (21.86, -1.072e-01, 2.0858e-03, -1.2552e-01, 2.5782e-01, -3.0313e-01, 1.8191e-01, -4.8912e-02, 0.0, 0.0),
    8: (-42.062, 1.3717e-02, -8.4776e-02, 6.969e-02, -3.5579e-02, 1.1364e-02, -1.9954e-03, 1.3428e-04, 0.0, 0.0),
    9: (-90.0, -1.177e-01, 5.7937e-02, -4.142e-02, 1.3771e-02, 5.3227e-03, -3.9126e-03, 5.9298e-04, 0.0, 0.0),
    10: (-4.1456, -1.0257e-01, 3.7771e-02, -1.2535e-02, -7.1953e-03, 6.371e-03, -1.9729e-03, 2.3947e-04, 0.0, 0.0),
    11: (5.9156, -1.5526e-02, 9.4257e-04, 3.5575e-03, 5.5837e-03, -1.0656e-02, 6.3099e-03, -1.7678e-03, 2.4254e-04, -1.3224e-05),
    12: (-3.6751, -1.1624e-01, 8.2385e-02, -5.6852e-02, 3.0348e-02, -1.128e-02, 2.8153e-03, -4.3475e-04, 3.6727e-05, -1.2877e-06),
    13: (-0.84826, -7.8598e-02, 3.1448e-02, -1.174e-02, 3.0491e-03, -5.3013e-04, 6.0456e-05, -4.3151e-06, 1.7432e-07, -3.0396e-09),
    14: (-3.7846, -1.9892e-02, 5.8473e-03, -1.6507e-03, 3.2287e-04, -4.1222e-05, 3.3754e-06, -1.7164e-07, 4.9425e-09, -6.1574e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10928608B2/embodiment-1")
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
