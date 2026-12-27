"""US10670837B2/embodiment-7: wide-angle lens, 7 elements, 4.25 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.25 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.45, None),  # 1: stop
    (2.215, 0.57, (1.545, 56)),
    (4.76, 0.118, None),
    (3.518, 0.2, (1.669, 19.5)),
    (3.306, 0.426, None),  # 5
    (-19.213, 0.571, (1.544, 56)),
    (-3.124, 0.085, None),
    (-5.238, 0.2, (1.669, 19.5)),
    (-159.779, 0.535, None),
    (-16.959, 0.578, (1.566, 37.4)),  # 10
    (-3.605, 0.02, None),
    (5.98, 0.293, (1.544, 56)),
    (487.642, 0.677, None),
    (1.521, 0.327, (1.511, 56.8)),
    (0.82, 0.75, None),  # 15
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.206, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.084414, 1.3246e-03, 1.1185e-02, -2.6681e-02, 4.3045e-02, -3.6811e-02, 1.6272e-02, -2.9079e-03),
    3: (-1.0, -4.6803e-02, 1.8952e-02, 7.1578e-03, -1.6178e-02, 9.9188e-03, -2.0786e-03, -1.8798e-04),
    4: (-29.836, -1.0599e-02, -9.0127e-02, 1.6623e-01, -1.5075e-01, 8.2412e-02, -2.4982e-02, 3.1174e-03),
    5: (-25.779, 3.4033e-02, -1.0505e-01, 1.7059e-01, -1.5265e-01, 8.6601e-02, -2.8459e-02, 4.3188e-03),
    6: (-90.0, -2.027e-02, -6.6845e-03, -5.6762e-02, 1.0831e-01, -1.1543e-01, 6.0977e-02, -1.3984e-02),
    7: (2.6445, 1.3057e-01, -3.0644e-01, 3.1972e-01, -2.1035e-01, 7.294e-02, -9.5218e-03, -4.2374e-04),
    8: (7.7698, 1.1435e-01, -4.0758e-01, 4.0175e-01, -2.1302e-01, 4.27e-02, 8.0618e-03, -3.1584e-03),
    9: (90.0, 9.8077e-03, -1.765e-01, 1.8009e-01, -1.1013e-01, 4.1583e-02, -8.9267e-03, 8.9693e-04),
    10: (-73.908, -3.9256e-02, 4.8549e-02, -3.5432e-02, 1.2266e-02, -2.0388e-03, 1.4966e-04, -3.8268e-06),
    11: (0.89939, -1.2888e-01, 1.3922e-01, -8.1917e-02, 2.8748e-02, -5.5659e-03, 5.4955e-04, -2.1636e-05),
    12: (-0.017101, 1.2763e-01, -7.7241e-02, 7.846e-03, 3.3838e-03, -1.1452e-03, 1.3443e-04, -5.6502e-06),
    13: (90.0, 2.7816e-01, -1.928e-01, 6.599e-02, -1.3566e-02, 1.6609e-03, -1.1101e-04, 3.1078e-06),
    14: (-12.697, -1.787e-01, 7.5149e-02, -1.8118e-02, 2.5727e-03, -2.1008e-04, 9.1756e-06, -1.6709e-07),
    15: (-4.249, -9.9336e-02, 4.1849e-02, -1.1673e-02, 1.9308e-03, -1.8097e-04, 8.8206e-06, -1.7301e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10670837B2/embodiment-7")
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
