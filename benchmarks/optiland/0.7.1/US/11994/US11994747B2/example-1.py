"""US11994747B2/example-1: miniature camera lens, 9 elements, 5.59 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.59 / 2
HALF_FIELD = 40.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.567, 0.667, (1.5443, 55.9)),  # 1: stop
    (23.255, 0.07, None),
    (4.802, 0.306, (1.6707, 19.2)),
    (3.11, 0.268, None),
    (8.687, 0.25, (1.6707, 19.2)),  # 5
    (7.516, 0.27, None),
    (65.796, 0.402, (1.5443, 55.9)),
    (-147.605, 0.03, None),
    (-226.728, 0.354, (1.5443, 55.9)),
    (-44.03, 0.337, None),  # 10
    (13.848, 0.488, (1.5443, 55.9)),
    (-12.382, 0.338, None),
    (-2.844, 0.296, (1.6707, 19.2)),
    (-3.093, 0.03, None),
    (4.723, 0.568, (1.5443, 55.9)),  # 15
    (9.768, 0.576, None),
    (-49.779, 0.853, (1.5443, 55.9)),
    (2.649, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.482, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.2671, 9.649e-05, -2.4e-04, 6.228e-04, -5.361e-04, 2.207e-04, -1.079e-05, -1.329e-05),
    2: (0.0, -1.766e-02, 2.265e-02, -1.417e-02, 4.946e-03, -7.561e-04, -4.444e-05, 1.791e-05),
    3: (-17.87, -2.223e-02, 2.355e-02, -1.367e-02, 4.928e-03, -9.022e-04, 1.83e-04, -3.072e-05),
    4: (-11.7, 2.053e-02, -1.42e-02, 1.186e-02, -5.527e-03, 1.953e-03, -3.777e-04, 2.32e-04),
    5: (0.0, -4.891e-03, -1.686e-03, 2.449e-04, 1.847e-04, 8.099e-05, 1.092e-04, 1.672e-05),
    6: (0.0, -4.165e-03, -3.237e-04, 4.579e-04, 2.143e-04, 6.892e-05, 7.539e-06, -1.172e-05),
    7: (0.0, -2.036e-02, -1.027e-02, -1.846e-04, -5.634e-04, 2.687e-04, 1.431e-04, 1.041e-05),
    8: (0.0, -7.143e-03, -1.221e-02, -1.575e-03, 1.795e-04, 1.804e-04, 7.668e-05, -7.487e-05),
    9: (0.0, -1.572e-02, -2.628e-03, 1.586e-03, 9.067e-05, 4.757e-05, 6.583e-07, -2.671e-05),
    10: (0.0, -4.584e-02, 3.664e-04, 1.576e-03, 4.963e-04, 5.646e-05, -3.661e-05, 5.72e-06),
    11: (0.0, -4.046e-02, -2.058e-04, -2.545e-03, 3.691e-06, 3.194e-04, 4.174e-05, -1.703e-05),
    12: (0.0, -5.179e-02, 1.038e-02, -2.135e-03, -1.284e-03, 1.129e-03, -2.683e-04, 2.127e-05),
    13: (0.6425, -1.026e-02, 2.166e-02, -1.218e-02, 4.166e-03, -6.787e-04, 2.93e-05, 2.197e-06),
    14: (-4.424, -1.782e-02, 1.533e-02, -8.556e-03, 2.351e-03, -3.048e-04, 1.71e-05, -3.994e-07),
    15: (0.0, -2.083e-02, 1.006e-04, -1.273e-03, 3.229e-04, -5.554e-05, 5.482e-06, -2.371e-07),
    16: (0.0, -4.94e-03, -9.342e-04, -5.409e-04, 1.13e-04, -7.97e-06, -1.691e-08, 2.544e-08),
    17: (0.0, -6.864e-02, 1.529e-02, -1.782e-03, 1.446e-04, -8.475e-06, 3.132e-07, -5.354e-09),
    18: (-4.616, -4.403e-02, 1.153e-02, -2.092e-03, 2.371e-04, -1.594e-05, 5.789e-07, -8.717e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11994747B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
