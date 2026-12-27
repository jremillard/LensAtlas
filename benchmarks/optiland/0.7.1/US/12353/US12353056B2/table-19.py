"""US12353056B2/table-19: miniature camera lens, 7 elements, 5.27 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.27 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.0223, 0.7892, (1.544, 56)),  # 1: stop
    (6.9084, 0.1223, None),
    (10.4059, 0.22, (1.68, 18.2)),
    (4.5486, 0.1554, None),
    (5.6741, 0.3336, (1.535, 55.7)),  # 5
    (17.0822, 0.403, None),
    (-29.3892, 0.2445, (1.68, 18.2)),
    (-150.0354, 0.3662, None),
    (6.5361, 0.22, (1.635, 24)),
    (5.38, 0.3764, None),  # 10
    (6.6808, 0.3298, (1.567, 37.4)),
    (-8.3587, 0.9144, None),
    (53.5712, 0.36, (1.535, 55.7)),
    (1.8127, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.6051, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-1.777, 2.657e-02, -4.293e-02, 2.234e-01, -7.485e-01, 1.657e+00, -2.537e+00, 2.75e+00, -2.14e+00, 1.197e+00, -4.764e-01, 1.317e-01, -2.399e-02, 2.588e-03, -1.252e-04),
    2: (-37.605, -3.018e-02, 1.573e-01, -7.782e-01, 2.539e+00, -5.601e+00, 8.637e+00, -9.546e+00, 7.657e+00, -4.464e+00, 1.87e+00, -5.481e-01, 1.066e-01, -1.235e-02, 6.442e-04),
    3: (34.794, -4.212e-02, 7.018e-02, 1.924e-01, -1.965e+00, 8.151e+00, -2.076e+01, 3.532e+01, -4.157e+01, 3.432e+01, -1.98e+01, 7.813e+00, -2.007e+00, 3.016e-01, -2.009e-02),
    4: (12.329, -1.594e-02, -4.203e-01, 5.381e+00, -3.735e+01, 1.699e+02, -5.316e+02, 1.175e+03, -1.859e+03, 2.113e+03, -1.71e+03, 9.61e+02, -3.564e+02, 7.838e+01, -7.743e+00),
    5: (6.91, -2.271e-02, -4.628e-02, 1.856e-01, 7.51e-01, -8.927e+00, 3.859e+01, -9.978e+01, 1.711e+02, -2.015e+02, 1.639e+02, -9.049e+01, 3.239e+01, -6.782e+00, 6.305e-01),
    6: (95.604, -2.978e-02, 1.118e-01, -6.92e-01, 2.884e+00, -8.74e+00, 2.023e+01, -3.606e+01, 4.895e+01, -4.956e+01, 3.642e+01, -1.87e+01, 6.323e+00, -1.258e+00, 1.11e-01),
    7: (38.103, -7.446e-02, 1.426e-01, -1.639e+00, 1.058e+01, -4.372e+01, 1.22e+02, -2.389e+02, 3.346e+02, -3.376e+02, 2.436e+02, -1.227e+02, 4.102e+01, -8.174e+00, 7.352e-01),
    8: (-99.0, -9.421e-02, 2.74e-01, -1.896e+00, 8.673e+00, -2.686e+01, 5.786e+01, -8.889e+01, 9.885e+01, -7.985e+01, 4.645e+01, -1.897e+01, 5.168e+00, -8.433e-01, 6.237e-02),
    9: (-44.474, -1.718e-01, 3.351e-01, -1.286e+00, 4.119e+00, -9.336e+00, 1.483e+01, -1.673e+01, 1.352e+01, -7.797e+00, 3.167e+00, -8.784e-01, 1.568e-01, -1.6e-02, 6.933e-04),
    10: (1.24, -2.137e-01, 2.49e-01, -6.205e-01, 1.493e+00, -2.714e+00, 3.561e+00, -3.37e+00, 2.303e+00, -1.132e+00, 3.958e-01, -9.568e-02, 1.517e-02, -1.418e-03, 5.907e-05),
    11: (2.208, -3.315e-02, -2.244e-02, 5.887e-02, -1.214e-01, 1.135e-01, -4.726e-02, -3.47e-03, 1.477e-02, -8.368e-03, 2.587e-03, -4.923e-04, 5.743e-05, -3.776e-06, 1.073e-07),
    12: (7.014, 2.557e-02, -1.868e-02, 6.422e-02, -1.407e-01, 1.51e-01, -9.934e-02, 4.427e-02, -1.397e-02, 3.17e-03, -5.145e-04, 5.829e-05, -4.375e-06, 1.953e-07, -3.921e-09),
    13: (80.572, -3.117e-01, 2.792e-01, -1.756e-01, 8.032e-02, -2.678e-02, 6.562e-03, -1.19e-03, 1.599e-04, -1.586e-05, 1.143e-06, -5.822e-08, 1.983e-09, -4.053e-11, 3.755e-13),
    14: (-13.59, -1.284e-01, 9.165e-02, -4.555e-02, 1.626e-02, -4.285e-03, 8.43e-04, -1.244e-04, 1.374e-05, -1.125e-06, 6.699e-08, -2.809e-09, 7.831e-11, -1.298e-12, 9.655e-15),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12353056B2/table-19")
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
