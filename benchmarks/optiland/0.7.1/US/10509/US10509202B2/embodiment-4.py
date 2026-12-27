"""US10509202B2/embodiment-4: wide-angle lens, 6 elements, 1.38 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.38 / 1.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.276, 0.8, (1.716, 54.8)),  # 1
    (3.305, 0.286, None),
    (1.148, 0.733, (1.538, 56)),
    (0.714, 1.988, None),
    (12.442, 0.403, (1.641, 20.4)),  # 5
    (-12.626, 1.016, None),
    (-2.63, 1.473, (1.538, 56)),
    (-2.664, 0.658, None),
    (INF, -0.199, None),  # 9: stop
    (3.785, 0.989, (1.538, 56)),  # 10
    (-3.658, 2.043, None),
    (2.175, 0.672, (1.538, 55.3)),
    (3.736, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.437, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-2.1642, 7.7162e-02, -4.9393e-02, 1.3056e-02, -1.8239e-03, 1.3563e-04, -4.2791e-06),
    4: (-1.3123, 6.7716e-02, -6.9346e-02, 2.387e-02, -3.9456e-03, 2.8336e-04, -5.7545e-06),
    5: (19.957, 2.3556e-02, 1.4483e-02, -1.358e-02, 4.581e-03, -7.1314e-04, 4.0169e-05),
    6: (-90.0, 2.9007e-02, 1.5527e-02, -1.3729e-02, 4.89e-03, -6.1502e-04, 3.5756e-06),
    7: (-0.098957, 5.3469e-03, -1.1028e-02, 8.0427e-03, -3.4639e-03, 9.1633e-04, -9.4327e-05),
    8: (-1.7812, -7.3527e-03, 1.3629e-03, 7.9789e-04, -1.811e-04, -1.7417e-05, 2.6177e-05),
    10: (-0.47688, -1.1218e-02, 2.2535e-03, -1.4942e-03, 4.7584e-04, -7.7404e-05, 0.0),
    11: (-3.1846, -1.6292e-02, 2.4631e-03, -1.3172e-03, 4.6925e-04, -8.514e-05, 0.0),
    12: (-1.6066, -2.3087e-02, 1.4348e-02, -1.3169e-02, 3.2006e-03, -6.9579e-04, 9.3602e-05),
    13: (2.2528, -6.8319e-02, 5.6377e-02, -4.762e-02, 1.6642e-02, -2.7903e-03, 1.7577e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10509202B2/embodiment-4")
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
