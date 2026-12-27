"""US12736779B2/table-1: miniature camera lens, 8 elements, 6.257 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.257 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-95.599, 0.8, (1.7725, 49.62)),  # 1
    (4.676, 2.453, None),
    (850.431, 3.0, (1.6561, 21.24)),
    (-11.314, 0.375, None),
    (INF, 1.224, None),  # 5: stop
    (18.989, 3.0, (1.7421, 49.25)),
    (-7.543, 0.5, None),
    (-11.521, 1.0, (1.6561, 21.24)),
    (16.079, 0.108, None),
    (96.844, 2.999, (1.5365, 56.5)),  # 10
    (-7.07, 0.118, None),
    (8.648, 1.503, (1.6561, 21.24)),
    (5.004, 1.244, None),
    (68.109, 2.808, (1.5365, 56.5)),
    (-9.68, 0.146, None),  # 15
    (48.466, 2.845, (1.5365, 56.5)),
    (28.696, 0.8, None),
    (INF, 0.9, (1.5168, 64.17)),
    (INF, 2.9, None),
    (INF, 0.457, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.283e-06, 1.349e-07, 1.263e-06, -2.811e-08),
    4: (0.0, 1.699e-05, 1.385e-06, 8.377e-07, -4.042e-08),
    6: (0.0, -3.639e-04, 1.608e-05, -1.15e-07, -2.348e-10),
    7: (0.0, 1.105e-03, -5.131e-05, 1.93e-06, -2.183e-08),
    8: (0.0, 5.591e-04, -5.521e-05, 3.333e-06, -9.631e-08),
    9: (0.0, 7.228e-04, -2.778e-05, 7.318e-07, -2.661e-08),
    10: (0.0, 4.097e-03, -1.301e-04, 1.891e-06, -3.473e-09),
    11: (0.0, 2.731e-03, -3.056e-05, -1.123e-06, 5.68e-08),
    12: (0.0, -3.618e-03, 1.34e-04, -2.777e-06, 4.384e-08),
    13: (0.0, -5.556e-03, 1.971e-04, -6.892e-06, 2.328e-07),
    14: (0.0, 2.406e-03, -1.586e-04, 6.277e-06, -1.231e-07),
    15: (0.0, 1.823e-03, 4.749e-05, -4.3e-06, 6.348e-08),
    16: (0.0, -7.404e-04, 1.056e-04, -5.764e-06, 1.008e-07),
    17: (0.0, -1.862e-03, 7.12e-05, -2.61e-06, 3.519e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12736779B2/table-1")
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
