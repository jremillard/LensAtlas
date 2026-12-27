"""US11860447B2/embodiment-1: camera lens, 5 elements, 10.64 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.64 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.256, None),  # 1: stop
    (2.938, 2.09, (1.545, 56.1)),
    (-12.898, 0.087, None),
    (8.97, 0.334, (1.686, 18.4)),
    (3.684, 2.768, None),  # 5
    (-8.694, 0.28, (1.544, 56)),
    (5.242, 0.051, None),
    (INF, 0.579, None),
    (-16.102, 0.358, (1.686, 18.4)),
    (-15.248, 0.6, None),  # 10
    (-4.027, 0.935, (1.705, 17)),
    (-5.152, 0.331, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.134, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.42839, -5.4892e-04, 9.574e-04, -4.1157e-04, 8.5576e-05, -8.0394e-06, 5.5999e-08, 1.5148e-08, 0.0, 0.0),
    3: (23.682, -8.0833e-03, 8.9242e-03, -3.176e-03, 6.3057e-04, -6.8589e-05, 3.2666e-06, 0.0, 0.0, 0.0),
    4: (-53.976, -2.2873e-02, 1.049e-02, -1.3475e-03, -2.4192e-04, 8.9532e-05, -6.9512e-06, 0.0, 0.0, 0.0),
    5: (-19.569, 2.3809e-02, -2.3403e-02, 1.762e-02, -7.2074e-03, 1.6114e-03, -1.7676e-04, 6.8738e-06, 0.0, 0.0),
    6: (27.782, -3.2273e-03, -1.0498e-01, 1.3486e-01, -1.1627e-01, 6.6637e-02, -2.2785e-02, 3.4278e-03, 0.0, 0.0),
    7: (-17.596, 7.8118e-03, -2.1292e-02, -3.6901e-02, 5.6641e-02, -3.0065e-02, 5.5488e-03, 0.0, 0.0, 0.0),
    9: (47.662, -1.9944e-01, 5.2137e-01, -8.5163e-01, 7.0334e-01, -3.1599e-01, 6.9241e-02, -3.8294e-03, -5.4761e-04, 0.0),
    10: (48.552, -1.7884e-01, 4.2954e-01, -6.0271e-01, 4.6265e-01, -2.1118e-01, 5.7774e-02, -8.7014e-03, 5.5027e-04, 0.0),
    11: (-16.22, -1.0008e-01, 1.2025e-01, -7.8992e-02, 2.4231e-02, 2.6471e-04, -2.5868e-03, 8.0285e-04, -1.0595e-04, 5.3479e-06),
    12: (-3.1122, -1.3364e-01, 1.0467e-01, -5.6273e-02, 2.0665e-02, -5.4504e-03, 1.0747e-03, -1.5802e-04, 1.5228e-05, -6.7986e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11860447B2/embodiment-1")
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
