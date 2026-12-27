"""US9348117B1/embodiment-4: miniature camera lens, 6 elements, 3.96 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.267, None),  # 1: stop
    (2.01, 0.677, (1.544, 55.9)),
    (31.53, 0.075, None),
    (3.387, 0.245, (1.639, 23.5)),
    (2.023, 0.342, None),  # 5
    (7.311, 0.627, (1.544, 55.9)),
    (-4.347, 0.207, None),
    (-1.187, 0.464, (1.639, 23.5)),
    (-1.778, 0.05, None),
    (2.354, 0.522, (1.544, 55.9)),  # 10
    (2.782, 0.319, None),
    (1.829, 0.561, (1.535, 55.7)),
    (1.353, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.439, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.066747, -1.4946e-02, 4.4515e-02, -8.2974e-02, 5.8251e-02, -1.404e-02, -4.8508e-03, 0.0),
    3: (-88.637, -1.1394e-01, 2.5658e-01, -3.9323e-01, 3.301e-01, -1.6484e-01, 3.4484e-02, 0.0),
    4: (-62.243, -8.0633e-02, 1.4671e-01, -1.5624e-01, 9.4313e-02, -4.7033e-02, 1.3813e-02, 0.0),
    5: (-27.217, 1.3795e-01, -3.9084e-01, 6.9752e-01, -7.3331e-01, 4.0298e-01, -9.2071e-02, 0.0),
    6: (-87.787, -5.7451e-02, -1.4867e-02, -1.7856e-02, -1.4198e-03, 2.476e-03, -5.672e-03, 0.0),
    7: (-8.4534, -1.0116e-01, 4.2395e-02, -9.9994e-02, 4.3574e-02, 8.1761e-02, -9.6887e-02, 2.7818e-02),
    8: (-0.94945, 8.9792e-02, 9.283e-03, -2.2169e-01, 3.528e-01, -2.1724e-01, 4.6714e-02, 0.0),
    9: (-8.8397, -7.6522e-02, -1.3175e-02, 4.3013e-02, -1.6002e-02, 1.111e-03, 7.6513e-04, 0.0),
    10: (-11.847, 1.1969e-01, -2.1348e-01, 1.6043e-01, -8.6119e-02, 2.4413e-02, -2.5903e-03, 0.0),
    11: (-35.918, 9.454e-02, -7.4155e-02, 1.7788e-02, -1.5586e-03, 4.3975e-05, -4.4295e-06, 0.0),
    12: (-1.0187, -3.3501e-01, 1.4786e-01, -3.464e-02, 4.2108e-03, -1.2426e-04, -2.439e-05, 1.8097e-06),
    13: (-0.97968, -3.022e-01, 1.5623e-01, -6.449e-02, 1.8046e-02, -3.0708e-03, 2.8257e-04, -1.0718e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348117B1/embodiment-4")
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
