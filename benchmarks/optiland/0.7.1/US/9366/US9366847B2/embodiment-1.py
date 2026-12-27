"""US9366847B2/embodiment-1: miniature camera lens, 7 elements, 5.3 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.3 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.308, None),  # 1: stop
    (2.654, 0.452, (1.544, 55.9)),
    (3.716, 0.059, None),
    (3.744, 0.625, (1.544, 55.9)),
    (96.858, 0.069, None),  # 5
    (2.738, 0.26, (1.633, 23.4)),
    (1.846, 0.722, None),
    (INF, 0.963, (1.544, 55.9)),
    (-1.633, 0.078, None),
    (-1.256, 0.614, (1.633, 23.4)),  # 10
    (-1.547, 0.062, None),
    (-3.216, 0.4, (1.633, 23.4)),
    (-4.433, 1.121, None),
    (27.704, 0.35, (1.535, 55.7)),
    (2.151, 0.6, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.325, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.5617, 1.4436e-02, 5.6396e-03, -5.7355e-03, 1.8196e-03, 9.7976e-04, -4.8334e-04, 6.0586e-05),
    3: (-20.0, -1.1067e-02, 8.014e-03, -3.9058e-03, 4.4662e-03, 8.0133e-04, -4.1346e-04, -9.3249e-05),
    4: (-2.8093, -3.725e-02, 2.9977e-02, -2.0926e-02, 1.2453e-02, -4.8342e-04, -1.47e-03, 2.0429e-04),
    5: (-1.0, 5.5248e-03, -6.55e-03, 1.6038e-03, -6.8835e-03, 6.1358e-03, -2.2356e-03, 2.2791e-04),
    6: (-1.0472, -8.0256e-02, 3.1166e-02, -2.7591e-02, 1.5033e-02, -5.0952e-03, 1.1335e-03, -1.2196e-04),
    7: (-1.7034, -6.4892e-02, 3.3539e-02, -1.5958e-02, 5.2506e-03, -6.3505e-04, -4.8209e-05, 2.3866e-05),
    8: (-1.0, -1.5344e-02, -1.4815e-02, 1.6363e-02, -1.2418e-02, 6.1466e-03, -1.7585e-03, 2.0236e-04),
    9: (-4.5573, -4.0939e-03, -3.5512e-02, 2.7556e-02, -1.2172e-02, 3.3438e-03, -5.2931e-04, 4.0681e-05),
    10: (-1.9931, 1.1503e-01, -8.2179e-02, 4.2696e-02, -1.5553e-02, 3.4548e-03, -3.7288e-04, 1.1639e-05),
    11: (-2.3831, 7.5666e-02, -3.1274e-02, 1.07e-02, -4.1447e-03, 8.1224e-04, -6.0865e-05, 8.6034e-07),
    12: (-20.0, -2.5444e-02, 5.9287e-03, 2.4093e-03, -1.4394e-03, -5.3124e-05, 7.1367e-05, -6.2088e-06),
    13: (0.75348, -7.4794e-03, -6.9438e-03, 9.5491e-03, -3.6088e-03, 6.7027e-04, -6.2123e-05, 2.2913e-06),
    14: (-6.1423, -6.4411e-02, 1.1584e-02, -9.4024e-04, 4.1629e-05, -1.0641e-06, 1.824e-08, -2.5563e-10),
    15: (-6.2822, -3.5213e-02, 8.5452e-03, -1.6035e-03, 1.9535e-04, -1.5661e-05, 7.3114e-07, -1.4448e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366847B2/embodiment-1")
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
