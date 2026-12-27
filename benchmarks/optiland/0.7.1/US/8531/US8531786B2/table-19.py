"""US8531786B2/table-19: miniature camera lens, 5 elements, 2.96 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.96 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.5164, 0.4, (1.544, 55.9)),  # 1
    (-2.10114, -0.045, None),
    (INF, 0.277, None),  # 3: stop
    (9.5299, 0.29, (1.65, 21.4)),
    (1.86712, 0.267, None),  # 5
    (4.3095, 0.411, (1.543, 56.5)),
    (-222.0058, 0.368, None),
    (-3.0267, 0.69, (1.514, 56.8)),
    (-0.72327, 0.13, None),
    (3.7169, 0.44, (1.53, 55.8)),  # 10
    (0.66909, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.181, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (47.9685, -1.64173e-01, -5.43124e-02, -3.54434e-01, 7.95098e-02, 1.03152e+00, -1.97355e+00),
    2: (-6.66867, -7.91033e-02, -1.52212e-01, -5.85099e-02, 1.82446e-01, 2.81019e-01, -1.04946e+00),
    4: (3.0, 1.0253e-01, -2.63808e-01, 3.43161e-01, 3.53869e-01, -2.32687e+00, 2.63142e+00),
    5: (-4.30281, 3.20005e-02, -5.90405e-02, 1.31413e-01, -2.11324e-01, 6.34594e-02, 1.1752e-01),
    6: (-8.58192, -1.20354e-01, -5.01619e-02, 2.50253e-01, -2.5592e-01, 1.19385e-01, 0.0),
    7: (-20.0, -9.17196e-02, -9.95546e-02, 1.37767e-01, -7.45911e-02, 2.56752e-02, 0.0),
    8: (4.45444, 4.46124e-02, 6.65981e-02, -2.15742e-01, 3.07424e-01, -1.70631e-01, 3.58601e-02),
    9: (-3.42382, -1.26749e-01, 1.3366e-01, -1.0766e-01, 7.40354e-02, -1.60621e-02, 5.52373e-05),
    10: (-1.0, -1.4438e-01, 1.64936e-03, 2.14288e-02, -7.18107e-03, -1.31822e-03, 7.22255e-04),
    11: (-4.3564, -9.41956e-02, 3.59961e-02, -1.13323e-02, 1.85296e-03, -1.79998e-04, 7.01791e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8531786B2/table-19")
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
