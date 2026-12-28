"""US10578836B2/embodiment-3: miniature camera lens, 7 elements, 3.805 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.805 / 2.2
HALF_FIELD = 38.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.15, None),  # 1: stop
    (33.3483, 0.21, (1.6713, 19.24)),
    (11.1244, 0.027, None),
    (2.6835, 0.56, (1.5445, 55.99)),
    (-5.7817, 0.03, None),  # 5
    (2.9004, 0.244, (1.6713, 19.24)),
    (2.4514, 0.514, None),
    (8.9907, 0.292, (1.6713, 19.24)),
    (5.2087, 0.14, None),
    (-4.7215, 1.41, (1.5352, 56.09)),  # 10
    (-0.747, 0.03, None),
    (-3.0793, 0.283, (1.5352, 56.09)),
    (-11.5086, 0.03, None),
    (5.4464, 0.5, (1.883, 40.81)),
    (1.0689, 0.547, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (42.411, -1.3816e-01, 5.3151e-02, -2.2368e-02, 1.1386e-02, 6.1229e-02, -1.0285e-01, 4.8712e-02),
    3: (-71.652, -2.1156e-01, 1.9728e-01, -2.4663e-01, 3.995e-01, -4.237e-01, 2.4115e-01, -5.449e-02),
    4: (-8.4296, -2.3617e-03, 2.8581e-02, -3.589e-02, 3.6074e-03, -9.6841e-03, 2.3571e-02, -1.5627e-02),
    5: (-85.89, -1.3997e-02, -2.2212e-01, 3.7084e-01, -3.743e-01, 2.3326e-01, -8.2456e-02, 8.9766e-03),
    6: (0.0, -8.0914e-02, -1.9332e-01, 4.0965e-01, -4.4557e-01, 3.5705e-01, -1.8496e-01, 4.119e-02),
    7: (0.0, -1.2243e-01, -7.1122e-03, 3.6498e-02, -5.5919e-02, 8.3286e-02, -6.9366e-02, 1.9581e-02),
    8: (15.819, -1.6288e-01, -8.8923e-03, -2.5591e-02, 1.1602e-02, 2.2721e-02, -1.4925e-02, 2.7911e-03),
    9: (7.5383, -1.1788e-01, 1.1221e-02, 3.8186e-03, 2.8464e-03, 3.2434e-03, -9.1107e-04, -2.283e-04),
    10: (4.3162, 1.6855e-02, 2.2227e-02, -8.1937e-03, -1.1241e-04, 1.3318e-03, 3.1606e-04, -2.7528e-04),
    11: (-3.4227, -6.8184e-02, 2.3198e-02, -2.0283e-03, -3.5227e-04, -1.8434e-05, 4.0504e-05, 2.064e-05),
    12: (-41.241, -4.4564e-02, -2.3789e-03, 1.3443e-04, -3.0054e-04, 1.7939e-06, -1.7494e-06, 8.4027e-06),
    13: (25.727, 2.3958e-02, -8.5484e-03, -1.5576e-04, 1.3219e-04, 2.1606e-05, -8.0512e-07, -6.0999e-07),
    14: (-41.017, 1.3155e-03, -1.1562e-03, -9.108e-05, 8.087e-06, 2.7394e-06, 2.8372e-07, -6.6853e-08),
    15: (-8.4323, -1.8128e-02, 2.9487e-03, -2.7804e-04, -7.6454e-07, 6.4159e-07, 1.3139e-07, -8.8333e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10578836B2/embodiment-3")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
