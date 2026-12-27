"""US11493735B2/example-11: miniature camera lens, 9 elements, 5.88 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.88 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.492, 0.701, (1.5443, 55.9)),  # 1: stop
    (24.794, 0.061, None),
    (5.037, 0.325, (1.6707, 19.2)),
    (3.171, 0.473, None),
    (-111.943, 0.271, (1.5443, 55.9)),  # 5
    (-27.965, 0.085, None),
    (-23.829, 0.315, (1.5443, 55.9)),
    (-41.369, 0.034, None),
    (-93.853, 0.303, (1.5443, 55.9)),
    (68.633, 0.287, None),  # 10
    (13.344, 0.556, (1.5443, 55.9)),
    (-15.723, 0.381, None),
    (-2.912, 0.25, (1.6707, 19.2)),
    (-3.138, 0.021, None),
    (5.153, 0.609, (1.5443, 55.9)),  # 15
    (14.966, 0.565, None),
    (-70.744, 0.732, (1.5443, 55.9)),
    (2.801, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.673, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.1508, -3.691e-04, -2.979e-03, 2.002e-03, -1.43e-03, -3.908e-05, 1.525e-04, -5.164e-05),
    2: (0.0, -2.759e-02, 2.354e-02, -1.48e-02, 4.792e-03, -7.143e-04, -6.256e-05, 1.232e-05),
    3: (-14.78, -2.721e-02, 2.435e-02, -1.096e-02, 5.107e-03, -9.209e-04, 5.236e-05, 1.921e-06),
    4: (-11.19, 2.598e-02, -1.3e-02, 1.284e-02, -3.271e-03, 1.809e-03, -7.903e-04, 3.055e-04),
    5: (0.0, -1.999e-03, -5.816e-03, 1.493e-03, 4.374e-04, 5.99e-04, 1.795e-04, -3.093e-04),
    6: (0.0, -7.87e-04, -7.415e-03, 3.244e-03, 1.674e-03, -7.196e-05, -2.341e-04, -1.856e-04),
    7: (0.0, -1.565e-02, -1.04e-02, 2.043e-03, 4.245e-04, -5.155e-07, -6.692e-06, 1.935e-05),
    8: (0.0, -1.249e-02, -1.23e-02, -1.551e-03, 3.683e-04, 3.775e-04, 1.653e-04, -6.492e-05),
    9: (0.0, -2.558e-02, -4.394e-03, 1.05e-03, 4.24e-04, 4.901e-04, 1.185e-04, -1.05e-04),
    10: (0.0, -4.809e-02, -1.915e-03, 2.161e-03, 6.546e-04, -1.485e-04, -6.937e-05, 4.658e-05),
    11: (0.0, -4.481e-02, 2.015e-04, -2.263e-03, -2.38e-04, 2.892e-04, 7.178e-05, -1.53e-05),
    12: (0.0, -5.789e-02, 1.562e-02, -2.759e-03, -1.411e-03, 1.126e-03, -2.663e-04, 2.276e-05),
    13: (0.5987, -1.55e-02, 2.482e-02, -1.245e-02, 4.086e-03, -6.749e-04, 3.034e-05, 1.744e-06),
    14: (-2.295, -1.726e-02, 1.55e-02, -8.307e-03, 2.359e-03, -3.095e-04, 1.608e-05, -4.282e-07),
    15: (0.0, -2.556e-02, 4.458e-05, -1.108e-03, 2.125e-04, -4.245e-05, 8.526e-06, -7.589e-07),
    16: (0.0, 3.991e-03, -2.689e-03, -3.864e-04, 1.291e-04, -9.728e-06, -1.999e-07, 3.774e-08),
    17: (0.0, -6.475e-02, 1.504e-02, -1.792e-03, 1.447e-04, -8.411e-06, 3.179e-07, -5.712e-09),
    18: (-5.48, -4.35e-02, 1.085e-02, -2.033e-03, 2.373e-04, -1.6e-05, 5.764e-07, -8.639e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11493735B2/example-11")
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
