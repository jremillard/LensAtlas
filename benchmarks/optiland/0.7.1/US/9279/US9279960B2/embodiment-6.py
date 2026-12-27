"""US9279960B2/embodiment-6: miniature camera lens, 6 elements, 4.11 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.11 / 1.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.741, 0.78, (1.544, 55.9)),  # 1
    (118.873, -0.025, None),
    (INF, 0.075, None),  # 3: stop
    (-67.735, 0.22, (1.639, 23.5)),
    (4.489, 0.504, None),  # 5
    (8.052, 0.221, (1.639, 23.5)),
    (6.822, 0.322, None),
    (-3.802, 0.595, (1.544, 55.9)),
    (-4.756, 0.05, None),
    (-9.697, 0.329, (1.544, 55.9)),  # 10
    (-9.694, 0.052, None),
    (1.263, 0.8, (1.535, 55.7)),
    (1.268, 0.8, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.43, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.64753, -2.029e-02, 1.2197e-02, -5.3723e-02, 5.1906e-02, -2.9213e-02, 2.51e-03, 0.0),
    2: (-1.0, -7.6502e-02, 1.4277e-01, -1.6745e-01, 9.3589e-02, -2.7954e-02, 3.8796e-03, 0.0),
    4: (-1.0, -8.2842e-02, 2.5162e-01, -3.2066e-01, 2.6216e-01, -1.2303e-01, 3.1066e-02, 0.0),
    5: (-20.0, -4.5686e-03, 1.6486e-01, -3.2605e-01, 4.4299e-01, -3.324e-01, 1.0985e-01, 0.0),
    6: (-1.0, -1.4581e-01, -9.3509e-02, 1.109e-01, -9.4063e-02, -1.1869e-01, 2.0298e-01, -7.0123e-02),
    7: (1.0, -1.1697e-01, -7.0881e-02, 1.7357e-01, -2.4735e-01, 1.876e-01, -6.1716e-02, 7.7293e-03),
    8: (-3.3526, -1.6507e-01, 1.3288e-01, -4.494e-02, 9.7447e-03, -1.442e-03, 1.1259e-04, 0.0),
    9: (2.9007, -4.5874e-01, 6.3344e-01, -6.8376e-01, 5.0727e-01, -2.2874e-01, 5.6589e-02, -5.8554e-03),
    10: (-20.0, 2.4877e-01, -2.328e-01, 1.0355e-01, -2.915e-02, 4.7852e-03, -3.306e-04, 0.0),
    11: (-20.0, 3.3473e-01, -2.8926e-01, 1.3684e-01, -4.0892e-02, 7.4416e-03, -7.4944e-04, 3.1845e-05),
    12: (-2.7986, -2.2592e-01, 1.4878e-01, -5.3186e-02, 1.1371e-02, -1.4486e-03, 1.0184e-04, -3.0538e-06),
    13: (-3.1723, -1.1429e-01, 5.1415e-02, -1.6342e-02, 3.5716e-03, -4.7945e-04, 3.5181e-05, -1.0791e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9279960B2/embodiment-6")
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
