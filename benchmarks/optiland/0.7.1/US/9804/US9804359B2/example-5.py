"""US9804359B2/example-5: miniature camera lens, 6 elements, 5.24 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.24 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.808, 0.599, (1.5346, 56.1)),  # 1: stop
    (69.814, 0.035, None),
    (14.102, 0.239, (1.6355, 23.9)),
    (3.128, 0.367, None),
    (3.37, 0.272, (1.5346, 56.1)),  # 5
    (3.081, 0.068, None),
    (22.344, 1.449, (1.5346, 56.1)),
    (-4.429, 0.426, None),
    (53.314, 0.899, (1.6355, 23.9)),
    (21.976, 0.224, None),  # 10
    (-5.646, 0.616, (1.5346, 56.1)),
    (4.12, 0.14, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.593, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.557e-03, 1.553e-02, -2.487e-02, 1.014e-02, 7.287e-03, -5.548e-03, -7.427e-04),
    2: (0.0, 1.957e-01, -4.863e-01, 5.797e-01, -3.684e-01, 1.009e-01, 2.639e-03, -6.075e-03),
    3: (0.0, 2.043e-01, -5.043e-01, 6.015e-01, -3.343e-01, 4.371e-02, 3.051e-02, -8.238e-03),
    4: (0.0, 5.405e-02, -1.039e-01, 1.503e-01, -6.189e-02, -4.7e-03, 4.611e-03, 3.742e-03),
    5: (0.0, -1.078e-01, -5.283e-02, 5.993e-02, -5.901e-02, 5.484e-02, -4.046e-02, 1.3e-02),
    6: (0.0, -9.475e-02, -1.889e-02, -9.223e-04, 1.652e-02, -1.303e-02, 2.006e-03, 1.614e-03),
    7: (0.0, 3.665e-03, 2.288e-02, -2.544e-02, 9.969e-03, -2.296e-04, 3.257e-04, -2.577e-04),
    8: (0.0, -3.951e-02, 3.025e-02, -1.547e-02, 6.984e-03, -4.257e-04, -6.366e-04, 1.345e-04),
    9: (0.0, -8.063e-02, 6.828e-03, -8.469e-03, 9.513e-04, 1.058e-03, -4.56e-04, 6.425e-05),
    10: (0.0, -5.865e-03, -1.177e-02, 1.617e-03, 2.259e-05, 3.791e-07, -7.731e-09, -1.444e-07),
    11: (0.0, -1.229e-02, 1.641e-03, 6.462e-05, 8.296e-06, -3.238e-06, 1.512e-07, -3.683e-09),
    12: (0.0, -5.783e-02, 1.199e-02, -1.296e-03, 5.588e-05, -4.218e-07, 3.508e-08, -5.051e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9804359B2/example-5")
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
