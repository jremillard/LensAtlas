"""US10466444B2/embodiment-7: miniature camera lens, 6 elements, 7.51 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.51 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.831, None),  # 1: stop
    (2.078, 0.827, (1.545, 56.1)),
    (9.214, 0.03, None),
    (4.631, 0.22, (1.669, 19.5)),
    (2.308, 0.03, None),  # 5
    (2.275, 0.626, (1.544, 56)),
    (5.415, 0.642, None),
    (INF, 0.553, None),
    (-18.614, 0.235, (1.566, 37.4)),
    (3.209, 0.315, None),  # 10
    (INF, 1.169, None),
    (-4.587, 0.608, (1.669, 19.5)),
    (-2.694, 0.06, None),
    (-1.988, 0.25, (1.544, 56)),
    (-3.339, 0.3, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.417, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.23154, -4.7027e-04, -3.2095e-03, 5.0884e-03, -4.6408e-03, 1.9539e-03, -3.3716e-04, 0.0),
    3: (19.738, 1.2542e-01, -1.3496e-01, 7.2667e-02, -1.7994e-02, 1.6466e-03, -2.6419e-05, 0.0),
    4: (-90.525, 1.893e-01, -2.4344e-01, 1.5903e-01, -5.691e-02, 1.16e-02, -1.1004e-03, 0.0),
    5: (-21.971, 2.3798e-01, -2.5677e-01, 1.4866e-01, -4.8661e-02, 1.377e-02, -2.6408e-03, 0.0),
    6: (-11.696, 1.7631e-01, -8.7204e-02, -2.0889e-02, 4.6529e-02, -1.6498e-02, 1.3107e-03, 0.0),
    7: (8.8606, -2.4499e-02, 1.6969e-02, -1.991e-02, 9.107e-03, -2.3565e-03, 1.47e-04, 0.0),
    9: (-99.0, -2.0143e-01, 5.7663e-02, 1.9367e-01, -6.6482e-01, 1.0245e+00, -8.0489e-01, 2.5546e-01),
    10: (-6.1063, -1.0284e-01, 7.6856e-02, 2.4726e-01, -7.5289e-01, 1.0772e+00, -7.7525e-01, 2.257e-01),
    12: (6.1214, -3.2602e-02, 5.6835e-02, -2.0131e-01, 2.8173e-01, -1.9403e-01, 6.3544e-02, -7.7874e-03),
    13: (0.48946, -1.5797e-01, 2.0919e-01, -1.9631e-01, 1.2364e-01, -4.9345e-02, 1.0343e-02, -7.9676e-04),
    14: (-7.9265, -3.3635e-01, 5.7256e-01, -5.0576e-01, 2.4963e-01, -6.9244e-02, 1.019e-02, -6.2279e-04),
    15: (-4.8719, -9.1822e-02, 2.3392e-01, -2.3871e-01, 1.2288e-01, -3.4896e-02, 5.2394e-03, -3.2452e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466444B2/embodiment-7")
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
