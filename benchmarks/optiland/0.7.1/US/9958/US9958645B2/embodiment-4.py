"""US9958645B2/embodiment-4: miniature camera lens, 6 elements, 3.94 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.94 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.336, None),  # 1: stop
    (1.419, 0.568, (1.544, 56)),
    (5.912, 0.068, None),
    (12.327, 0.23, (1.639, 23.3)),
    (3.26, 0.248, None),  # 5
    (3.264, 0.286, (1.544, 56)),
    (7.595, 0.419, None),
    (-2.189, 0.3, (1.639, 23.3)),
    (-2.846, 0.06, None),
    (2.243, 0.35, (1.544, 56)),  # 10
    (2.653, 0.329, None),
    (3.12, 0.641, (1.535, 55.8)),
    (1.747, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.283, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.43092, 1.4762e-02, -2.7778e-02, 1.9872e-01, -5.2291e-01, 6.0108e-01, -2.9286e-01, 0.0),
    3: (-52.311, -2.5802e-01, 6.4625e-01, -1.0781e+00, 1.3302e+00, -1.1583e+00, 4.1091e-01, 0.0),
    4: (90.0, -4.6613e-01, 1.4658e+00, -2.6664e+00, 3.4372e+00, -2.7174e+00, 9.2656e-01, 0.0),
    5: (-23.461, -2.1056e-01, 8.917e-01, -1.3593e+00, 1.2343e+00, -3.5023e-01, -8.4304e-02, 0.0),
    6: (-88.464, 9.3263e-02, -9.1297e-01, 2.4522e+00, -4.1444e+00, 3.8664e+00, -1.3882e+00, 0.0),
    7: (-89.854, -8.4412e-02, 1.374e-01, -9.4172e-01, 2.3015e+00, -3.0055e+00, 2.0962e+00, -5.4856e-01),
    8: (0.63263, 9.3045e-02, 3.9415e-02, -2.433e-01, 2.5931e-01, -1.4991e-01, 3.9969e-02, 0.0),
    9: (-14.409, -7.4113e-02, 3.4113e-02, 1.1347e-02, -2.4556e-02, 1.9008e-02, -6.3702e-03, 5.0668e-04),
    10: (-10.223, 5.7424e-02, -2.8407e-01, 3.2021e-01, -2.6921e-01, 1.4668e-01, -4.4694e-02, 5.6531e-03),
    11: (-24.813, 1.3482e-01, -2.6768e-01, 2.077e-01, -1.0762e-01, 3.537e-02, -6.5465e-03, 5.1355e-04),
    12: (-1.499, -2.9507e-01, 1.548e-01, -6.8355e-02, 2.3769e-02, -5.0409e-03, 5.6232e-04, -2.5396e-05),
    13: (-1.1551, -2.5917e-01, 1.4473e-01, -7.0502e-02, 2.3067e-02, -4.479e-03, 4.5982e-04, -1.905e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9958645B2/embodiment-4")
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
