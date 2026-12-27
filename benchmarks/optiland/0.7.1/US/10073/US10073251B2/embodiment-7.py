"""US10073251B2/embodiment-7: miniature camera lens, 6 elements, 3.67 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.67 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.132, None),  # 1: stop
    (2.43, 0.528, (1.545, 56)),
    (-12.019, 0.06, None),
    (-50.998, 0.232, (1.671, 19.5)),
    (14.806, 0.518, None),  # 5
    (-81.93, 0.245, (1.671, 19.5)),
    (7.034, 0.047, None),
    (-8.288, 0.823, (1.544, 55.9)),
    (-5.548, 0.044, None),
    (1.674, 0.4, (1.544, 55.9)),  # 10
    (5.97, 0.597, None),
    (1.895, 0.377, (1.544, 55.9)),
    (0.939, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.332, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1155, -1.6657e-02, -1.1859e-02, -3.143e-02, 6.1536e-02, -6.7283e-02, 1.6876e-02, 0.0),
    3: (-47.243, -1.3906e-01, 2.6325e-01, -3.0029e-01, 1.3885e-01, -7.5415e-02, 1.781e-02, 0.0),
    4: (73.875, -1.7668e-01, 4.0673e-01, -4.9964e-01, 2.404e-01, -6.3936e-02, -3.4794e-02, 0.0),
    5: (-73.227, -1.2555e-01, 1.4886e-01, -1.7672e-01, 2.8455e-02, -5.354e-04, 0.0, 0.0),
    6: (90.0, -3.3319e-01, 5.3696e-02, 9.8471e-02, -3.111e-02, 0.0, 0.0, 0.0),
    7: (22.635, -2.5915e-01, 2.9475e-02, 2.5566e-01, -3.9821e-01, 3.4761e-01, -1.4989e-01, 2.4176e-02),
    8: (-43.993, 3.129e-02, 2.9494e-02, -7.0898e-02, 4.4661e-02, -8.6921e-03, 0.0, 0.0),
    9: (7.3715, -2.9381e-01, 3.6893e-01, -2.8121e-01, 1.3051e-01, -3.6162e-02, 4.7152e-03, 0.0),
    10: (-9.6041, 1.3485e-01, -1.5391e-01, 6.1743e-02, -1.5837e-02, 1.1798e-03, 1.6447e-04, 0.0),
    11: (4.1295, 3.1327e-01, -3.913e-01, 2.4029e-01, -9.5948e-02, 2.3631e-02, -3.1427e-03, 1.7025e-04),
    12: (-0.44084, -3.8979e-01, 2.1273e-01, -1.1162e-01, 4.3363e-02, -9.9461e-03, 1.2082e-03, -6.1233e-05),
    13: (-3.4853, -1.8172e-01, 1.061e-01, -4.6556e-02, 1.3199e-02, -2.1957e-03, 1.9377e-04, -7.0011e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073251B2/embodiment-7")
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
