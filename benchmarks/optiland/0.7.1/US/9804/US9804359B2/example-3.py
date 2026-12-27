"""US9804359B2/example-3: miniature camera lens, 6 elements, 5.25 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.25 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.727, 0.617, (1.5346, 56.1)),  # 1: stop
    (32.201, 0.032, None),
    (9.306, 0.253, (1.6355, 23.9)),
    (2.701, 0.313, None),
    (2.737, 0.25, (1.5346, 56.1)),  # 5
    (2.432, 0.154, None),
    (10.599, 0.963, (1.5346, 56.1)),
    (-16.293, 0.483, None),
    (28.554, 1.019, (1.6355, 23.9)),
    (-104.758, 0.074, None),  # 10
    (509.641, 0.617, (1.5346, 56.1)),
    (3.782, 0.15, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.879, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.275e-03, 1.506e-02, -2.502e-02, 1.022e-02, 7.481e-03, -5.453e-03, -8.124e-04),
    2: (0.0, 1.959e-01, -4.86e-01, 5.801e-01, -3.682e-01, 1.007e-01, 2.512e-03, -6.153e-03),
    3: (0.0, 2.046e-01, -5.048e-01, 6.007e-01, -3.345e-01, 4.385e-02, 3.063e-02, -8.429e-03),
    4: (0.0, 5.203e-02, -1.042e-01, 1.51e-01, -6.225e-02, -5.391e-03, 4.785e-03, 5.905e-03),
    5: (0.0, -1.06e-01, -4.784e-02, 6.187e-02, -5.829e-02, 5.494e-02, -3.991e-02, 1.413e-02),
    6: (0.0, -9.13e-02, -1.97e-02, -7.342e-05, 1.771e-02, -1.223e-02, 2.304e-03, 1.605e-03),
    7: (0.0, 5.377e-04, 2.258e-02, -2.567e-02, 9.879e-03, -2.336e-04, 3.34e-04, -2.582e-04),
    8: (0.0, -4.852e-02, 3.138e-02, -1.518e-02, 6.993e-03, -4.409e-04, -6.411e-04, 1.341e-04),
    9: (0.0, -8.287e-02, 4.796e-03, -9.858e-03, 7.177e-04, 1.049e-03, -4.345e-04, 7.745e-05),
    10: (0.0, -4.018e-03, -1.192e-02, 1.593e-03, 2.292e-05, 5.31e-07, -6.085e-09, -1.503e-07),
    11: (0.0, -2.087e-02, 1.821e-03, 5.452e-05, 6.776e-06, -3.291e-06, 1.679e-07, 1.106e-09),
    12: (0.0, -5.508e-02, 1.107e-02, -1.315e-03, 6.066e-05, -2.695e-07, 2.391e-08, -6.295e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9804359B2/example-3")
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
