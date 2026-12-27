"""US8908295B1/embodiment-1: miniature camera lens, 6 elements, 4.4 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.4 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.268, None),  # 1: stop
    (2.078, 0.609, (1.544, 55.9)),
    (14.095, 0.2, None),
    (-3.361, 0.275, (1.64, 23.3)),
    (-14.778, 0.123, None),  # 5
    (2.301, 0.275, (1.64, 23.3)),
    (1.983, 0.095, None),
    (2.752, 0.616, (1.544, 55.9)),
    (13.004, 0.559, None),
    (-3.05, 0.602, (1.544, 55.9)),  # 10
    (-1.24, 0.233, None),
    (-9.59, 0.934, (1.535, 55.7)),
    (1.653, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.28, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-8.2715, 9.7678e-02, -6.0842e-02, 2.8108e-02, -1.6688e-02, 9.1599e-03, -4.6911e-03),
    3: (-1.0, -3.1774e-02, 1.6161e-03, 1.0252e-02, 1.6666e-05, -3.0392e-02, 1.4177e-02),
    4: (-28.882, 3.8251e-02, -7.6693e-03, 4.1824e-02, -5.1134e-02, 2.581e-03, 7.7054e-03),
    5: (-29.666, 8.3908e-02, -2.6504e-02, -1.5127e-02, 3.1282e-02, -3.5067e-02, 1.0282e-02),
    6: (1.6438, -1.6567e-01, 1.5119e-02, -3.7998e-02, 2.6061e-02, -1.0275e-02, 7.4298e-04),
    7: (-0.38035, -1.2205e-01, -1.4299e-02, 1.3309e-02, -4.6602e-04, 1.4345e-03, 0.0),
    8: (-2.0433, -2.0511e-02, -3.0954e-03, 3.5012e-04, 1.258e-03, 1.0521e-03, -8.1166e-04),
    9: (-30.0, 1.1378e-03, -1.7037e-03, 4.4906e-04, -4.4334e-04, -3.2969e-04, -5.4817e-05),
    10: (2.2402, 2.7042e-02, 1.1152e-03, -3.3345e-02, 3.0891e-02, -1.0617e-02, 1.4326e-03),
    11: (-3.6841, -6.6458e-02, 3.9729e-02, -2.7787e-02, 9.7745e-03, 1.8187e-04, -3.3818e-04),
    12: (-1.0, -3.9636e-02, -8.0149e-03, 7.0411e-03, -1.7457e-03, 1.1873e-04, 3.0573e-06),
    13: (-7.528, -3.5793e-02, 9.2783e-03, -1.9334e-03, 2.3472e-04, -1.6486e-05, 4.9346e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8908295B1/embodiment-1")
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
