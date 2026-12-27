"""US10185125B2/embodiment-8: miniature camera lens, 5 elements, 3.28 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.28 / 1.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.455, 0.477, (1.545, 56.1)),  # 1
    (3.523, 0.101, None),
    (INF, 0.241, None),  # 3: stop
    (-9.626, 0.358, (1.544, 56)),
    (-2.534, 0.03, None),  # 5
    (-10.485, 0.307, (1.66, 20.4)),
    (8.46, 0.451, None),
    (-1.945, 0.699, (1.588, 32.1)),
    (-0.72, 0.03, None),
    (-63.658, 0.617, (1.592, 27.6)),  # 10
    (0.905, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.246, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.63453, -3.7141e-02, 1.0936e-01, -3.7079e-01, 5.2497e-01, -3.5556e-01, 3.7373e-02, 0.0),
    2: (1.5372, 1.0444e-02, -8.605e-02, 2.4696e-01, -4.9602e-01, 2.5954e-01, 0.0, 0.0),
    4: (-14.475, -4.6122e-02, -1.39e-03, -6.1584e-01, 1.7732e+00, -2.6258e+00, 1.3894e+00, 0.0),
    5: (0.50225, -3.4572e-01, 1.0415e+00, -2.6174e+00, 3.4362e+00, -2.4035e+00, 6.4617e-01, 0.0),
    6: (16.732, -5.2632e-01, 1.4438e+00, -4.7617e+00, 1.0571e+01, -1.5572e+01, 1.3196e+01, -4.8464e+00),
    7: (18.134, -2.25e-01, 3.3321e-01, -7.4368e-01, 1.0832e+00, -9.7627e-01, 4.6483e-01, -7.8277e-02),
    8: (-3.4174, -1.8064e-01, 4.0085e-01, -1.2295e+00, 1.9705e+00, -1.7591e+00, 8.3317e-01, -1.5797e-01),
    9: (-3.0199, -1.1214e-01, -1.3177e-01, 4.0363e-01, -6.0483e-01, 4.7894e-01, -1.7807e-01, 2.4802e-02),
    10: (-1.0, -5.6756e-03, -9.2697e-02, 8.0398e-02, -3.1236e-02, 5.8126e-03, -4.1642e-04, 0.0),
    11: (-7.5122, -6.3079e-02, 2.0961e-02, -6.3072e-03, 1.2509e-03, -1.501e-04, 7.7536e-06, -2.9661e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185125B2/embodiment-8")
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
