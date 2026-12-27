"""US10895718B2/embodiment-3: wide-angle lens, 7 elements, 4.38 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.38 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.28, 0.29, (1.545, 56.1)),  # 1
    (-3.404, 0.03, None),
    (2.18, 0.568, (1.544, 56)),
    (3.849, 0.163, None),
    (INF, 0.288, None),  # 5: stop
    (31.199, 0.676, (1.545, 56.1)),
    (-4.261, -0.367, None),
    (INF, 0.662, None),
    (-3.497, 0.396, (1.669, 19.4)),
    (-9.441, 0.389, None),  # 10
    (-3.834, 0.592, (1.566, 37.4)),
    (-25.715, 0.03, None),
    (2.176, 0.691, (1.544, 56)),
    (-5.831, 0.427, None),
    (2.657, 0.546, (1.534, 55.9)),  # 15
    (1.149, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.361, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-22.499, 1.0898e-04, 9.9849e-03, -3.1441e-03, 6.3772e-04, -5.1654e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-29.398, -6.011e-03, 2.1334e-02, -7.8236e-03, 1.7667e-03, -1.0322e-04, 0.0, 0.0, 0.0, 0.0),
    3: (-0.76565, -9.1739e-03, 1.4974e-03, 4.3116e-03, -2.1598e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (3.2189, -5.1175e-02, 1.8366e-02, -1.3414e-02, 2.7747e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -2.3485e-02, -7.2733e-03, -5.4005e-03, 3.3556e-03, -2.9039e-03, 0.0, 0.0, 0.0, 0.0),
    7: (0.45693, -5.1348e-02, -1.1044e-02, 6.5458e-03, -1.5824e-03, -1.1167e-03, 0.0, 0.0, 0.0, 0.0),
    9: (3.9434, -8.05e-02, -4.1675e-02, 6.1151e-02, -2.3934e-02, 8.8088e-04, 1.23e-03, 0.0, 0.0, 0.0),
    10: (0.0, -2.3196e-02, -3.1521e-02, 2.6157e-02, -9.1268e-03, 1.0957e-03, 6.8055e-05, 0.0, 0.0, 0.0),
    11: (-44.862, -1.8033e-02, 6.2009e-02, -6.8964e-02, 3.8773e-02, -1.2724e-02, 2.4096e-03, -2.3798e-04, 9.2182e-06, 0.0),
    12: (0.0, -1.8084e-01, 1.4226e-01, -7.4553e-02, 2.5546e-02, -5.4511e-03, 7.0214e-04, -5.0189e-05, 1.5282e-06, 0.0),
    13: (-14.058, 4.4144e-02, -1.6738e-02, -2.3411e-03, 1.9806e-03, -4.768e-04, 6.3312e-05, -4.8195e-06, 1.9402e-07, -3.1809e-09),
    14: (-1.0, 2.0436e-01, -1.1286e-01, 3.5098e-02, -7.4562e-03, 1.0792e-03, -1.0205e-04, 5.9656e-06, -1.9488e-07, 2.7178e-09),
    15: (-1.0, -1.1348e-01, 1.8405e-02, -1.5385e-03, 1.3331e-04, -1.7602e-05, 1.7311e-06, -9.5771e-08, 2.7342e-09, -3.1645e-11),
    16: (-3.4866, -6.1742e-02, 1.6866e-02, -3.7387e-03, 6.1761e-04, -6.8082e-05, 4.7249e-06, -1.9696e-07, 4.4966e-09, -4.319e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895718B2/embodiment-3")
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
