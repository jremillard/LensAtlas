"""US12736779B2/table-5: miniature camera lens, 8 elements, 6.253 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.253 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-69.921, 0.8, (1.7725, 49.62)),  # 1
    (4.784, 2.683, None),
    (147.106, 2.955, (1.6561, 21.24)),
    (-10.563, 0.172, None),
    (INF, 1.491, None),  # 5: stop
    (20.787, 2.958, (1.7421, 49.25)),
    (-7.149, 0.13, None),
    (-10.443, 1.015, (1.6561, 21.24)),
    (22.574, 0.272, None),
    (-30.409, 2.953, (1.5365, 56.5)),  # 10
    (-6.433, 0.384, None),
    (9.225, 1.663, (1.6561, 21.24)),
    (5.048, 1.065, None),
    (75.554, 2.926, (1.5365, 56.5)),
    (-8.658, 0.42, None),  # 15
    (81.28, 2.787, (1.5365, 56.5)),
    (29.881, 0.8, None),
    (INF, 0.9, (1.5168, 64.17)),
    (INF, 2.9, None),
    (INF, 0.464, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.574e-05, 5.111e-06, 1.085e-06, -3.529e-08),
    4: (0.0, 2.083e-05, 1.313e-05, 1.483e-07, -2.221e-08),
    6: (0.0, -5.236e-04, 2.15e-05, -1.803e-07, -2.478e-11),
    7: (0.0, 1.183e-03, -5.738e-05, 2.133e-06, -2.13e-08),
    8: (0.0, 8.201e-04, -9.022e-05, 4.274e-06, -1.15e-07),
    9: (0.0, 1.375e-03, -7.995e-05, 1.631e-06, -1.56e-08),
    10: (0.0, 4.723e-03, -1.881e-04, 3.998e-06, -1.869e-08),
    11: (0.0, 2.384e-03, -2.131e-05, -3.727e-07, 4.389e-08),
    12: (0.0, -4.435e-03, 1.988e-04, -3.476e-06, 5.179e-09),
    13: (0.0, -6.455e-03, 3.205e-04, -1.609e-05, 6.484e-07),
    14: (0.0, 2.571e-03, -1.648e-04, 6.785e-06, -1.1e-07),
    15: (0.0, 1.865e-03, 8.296e-06, 2.244e-07, -4.209e-08),
    16: (0.0, -9.011e-04, 8.901e-05, -1.921e-06, -7.474e-09),
    17: (0.0, -1.776e-03, 7.708e-05, -1.912e-06, 1.1e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12736779B2/table-5")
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
