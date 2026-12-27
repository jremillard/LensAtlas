"""US10642003B2/table-19: miniature camera lens, 4 elements, 1.041 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 1.041 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.02, None),  # 1: stop
    (0.890166851, 0.21, (1.545, 55.96)),
    (-29.11040115, -0.01, None),
    (INF, 0.116, None),
    (10.67765398, 0.17, (1.642, 22.46)),  # 5
    (4.977771922, 0.049, None),
    (-1.191436932, 0.349, (1.545, 55.96)),
    (-0.248990674, 0.03, None),
    (-38.08537212, 0.176, (1.642, 22.46)),
    (0.372574476, 0.152, None),  # 10
    (INF, 0.21, (1.517, 64.13)),
    (INF, 0.185, None),
    (INF, 0.005, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.106629, 8.291155e-01, -2.398799e+01, 1.825378e+02, -6.211133e+02, -4.719066e+02, 0.0, 0.0, 0.0, 0.0),
    3: (0.0000002994179, -6.401113e-01, -1.265726e+01, 8.457286e+01, -2.157875e+02, -6.2036e+02, 0.0, 0.0, 0.0, 0.0),
    5: (-77.88754, -4.958114e+00, 1.299769e+02, -2.736977e+03, 2.908537e+04, -1.499597e+05, 2.992026e+05, 0.0, 0.0, 0.0),
    6: (-34.40335, -1.875957e+00, 8.56848e+01, -1.279044e+03, 8.661312e+03, -2.875274e+04, 3.764871e+04, 0.0, 0.0, 0.0),
    7: (-0.8522097, -4.878227e-01, 1.291242e+02, -1.979689e+03, 1.456076e+04, -5.97592e+04, 1.351676e+05, -1.329001e+05, 0.0, 0.0),
    8: (-4.735945, -2.490377e+00, 1.524149e+02, -4.841033e+03, 8.053747e+04, -7.936887e+05, 4.811528e+06, -1.762293e+07, 3.579891e+07, -3.094006e+07),
    9: (-22.77155, 1.672704e+01, -3.260722e+02, 3.373231e+03, -2.177676e+04, 8.951687e+04, -2.363737e+05, 3.983151e+05, -4.090689e+05, 2.056724e+05),
    10: (-0.8039778, -7.613206e+00, 3.374046e+01, -1.368453e+02, 4.049486e+02, -9.711797e+02, 1.942574e+03, -2.876356e+03, 2.562386e+03, -9.943657e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10642003B2/table-19")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
