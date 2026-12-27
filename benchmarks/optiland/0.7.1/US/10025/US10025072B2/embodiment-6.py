"""US10025072B2/embodiment-6: wide-angle lens, 6 elements, 2.11 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.11 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.041, None),  # 1: stop
    (1.71, 0.295, (1.544, 55.9)),
    (4.522, 0.138, None),
    (-31.903, 0.343, (1.544, 55.9)),
    (-2.666, -0.206, None),  # 5
    (INF, 0.263, None),
    (-41.17, 0.21, (1.66, 20.4)),
    (82.566, 0.154, None),
    (-1.049, 0.474, (1.544, 55.9)),
    (-0.636, 0.03, None),  # 10
    (-1.916, 0.3, (1.66, 20.4)),
    (-4.562, 0.03, None),
    (0.735, 0.351, (1.544, 55.9)),
    (0.522, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.233, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.11227, -1.0941e-01, 5.3349e-02, -9.999e-01, -1.4105e+00, 0.0, 0.0, 0.0),
    3: (-67.961, -7.8108e-02, -1.8743e+00, 4.8748e+00, -1.7086e+01, 0.0, 0.0, 0.0),
    4: (-70.655, -2.6449e-01, -3.8029e-01, -8.864e+00, 2.998e+01, -8.1729e+01, 0.0, 0.0),
    5: (-4.9796, -7.2635e-01, 1.411e-01, -4.9022e+00, 1.0819e+01, -5.7105e+00, 0.0, 0.0),
    7: (-77.49, -9.9047e-01, 9.3876e-01, -1.3936e+01, 4.0528e+01, -3.9333e+01, 1.2303e+01, 0.0),
    8: (-19.667, -1.0025e-01, -1.9836e+00, 3.4926e+00, -2.5855e+00, 1.014e+00, -1.7925e-01, 0.0),
    9: (-9.3044, -7.9895e-01, -3.3396e-01, 3.1577e+00, -1.1328e+00, -3.0123e+00, 2.5245e+00, -5.3553e-01),
    10: (-1.889, -4.354e-01, 8.279e-01, -3.2875e+00, 7.3319e+00, -6.8167e+00, 2.8247e+00, -4.3816e-01),
    11: (-1.0, 8.755e-01, -9.6562e-01, 3.0659e-01, 1.7739e-01, -2.1787e-01, 8.003e-02, -1.0088e-02),
    12: (-90.0, 7.3665e-01, -1.098e+00, 8.1088e-01, -3.6224e-01, 9.8377e-02, -1.4842e-02, 9.3709e-04),
    13: (-3.527, -2.6085e-02, -2.782e-01, 2.2953e-01, -8.2246e-02, 1.5369e-02, -1.4225e-03, 4.7712e-05),
    14: (-3.2662, -1.0634e-01, -6.075e-02, 7.2415e-02, -3.0312e-02, 5.9642e-03, -5.1013e-04, 1.2843e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10025072B2/embodiment-6")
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
