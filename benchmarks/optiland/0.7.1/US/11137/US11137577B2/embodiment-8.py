"""US11137577B2/embodiment-8: camera lens, 7 elements, 12 mm, f/2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 12 / 2.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.148, 2.899, (1.542, 62.9)),  # 1
    (206.946, 0.194, None),
    (INF, 0.178, None),  # 3: stop
    (-7.495, 0.25, (1.614, 26)),
    (3.313, 0.034, None),  # 5
    (2.177, 0.454, (1.544, 56)),
    (3.294, 0.84, None),
    (75.987, 0.25, (1.65, 21.8)),
    (2.248, 0.04, (1.485, 53.2)),
    (2.583, 0.614, (1.669, 19.5)),  # 10
    (-5.175, 0.4, None),
    (-3.445, 0.167, (1.614, 26)),
    (-9.787, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.072, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.072726, -1.8689e-03, 6.9078e-04, -3.7803e-04, 9.7272e-05, -1.4716e-05, 1.1484e-06, -4.2112e-08),
    2: (99.0, 1.7021e-02, -1.7362e-02, 7.3085e-03, -1.106e-03, -2.6947e-04, 1.1919e-04, -1.1779e-05),
    4: (-20.76, 2.1166e-01, -3.5479e-01, 3.1526e-01, -1.6989e-01, 5.4707e-02, -9.6509e-03, 7.1922e-04),
    5: (3.5289, 2.245e-01, -1.6425e-01, -2.6428e-01, 5.0812e-01, -3.4441e-01, 1.0767e-01, -1.3102e-02),
    6: (0.76792, -7.5722e-02, 3.5254e-01, -7.8849e-01, 8.3743e-01, -4.6737e-01, 1.3476e-01, -1.6012e-02),
    7: (3.9167, -1.1167e-01, 2.0624e-01, -3.1035e-01, 3.183e-01, -2.0869e-01, 8.1594e-02, -1.3828e-02),
    8: (99.0, 9.8487e-03, 2.4847e-02, -7.0823e-02, 7.38e-02, -4.1407e-02, 1.2578e-02, -1.5708e-03),
    9: (-43.291, 4.0795e-01, -2.3424e-02, -3.847e-01, 2.7238e-01, -1.0552e-01, 3.2869e-02, -5.428e-03),
    10: (-3.333, 7.2518e-02, 5.2023e-01, -9.7297e-01, 7.181e-01, -3.109e-01, 8.2092e-02, -1.0054e-02),
    11: (-38.878, -8.4238e-03, 5.3832e-02, -9.5161e-02, 8.0738e-02, -3.9683e-02, 1.0145e-02, -1.0174e-03),
    12: (1.7105, 4.0607e-02, -4.9107e-02, 5.412e-03, 9.4387e-04, 0.0, 0.0, 0.0),
    13: (9.617, 6.0391e-03, -3.889e-02, 1.2651e-02, -1.1601e-03, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 6: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11137577B2/embodiment-8")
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
