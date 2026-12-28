"""US10353181B1/embodiment-2: miniature camera lens, 6 elements, 3.801 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.801 / 2.1
HALF_FIELD = 38.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.784, 0.24, (1.8052, 25.46)),
    (1.872, 0.083, None),
    (1.708, 0.626, (1.5445, 55.99)),
    (-7.119, 0.511, None),  # 5
    (5.876, 0.23, (1.651, 21.51)),
    (3.245, 0.498, None),
    (-2.119, 0.645, (1.5352, 56.09)),
    (-1.267, 0.035, None),
    (11.263, 0.751, (1.5352, 56.09)),  # 10
    (-2.484, 0.389, None),
    (-2.676, 0.24, (1.7725, 49.5)),
    (2.419, 0.242, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-18.854, -9.8953e-03, -4.5272e-02, -4.0309e-02, 5.9657e-02, 2.4232e-02, -8.9517e-02, 4.5251e-02),
    3: (-9.4784, -2.7326e-03, -3.0608e-02, -7.7578e-02, 9.5527e-02, -2.3091e-02, -3.5848e-02, 2.2228e-02),
    4: (-6.2631, 8.9651e-02, 1.6847e-02, -4.9919e-02, 4.7746e-02, -3.6561e-03, -1.183e-02, 3.8317e-03),
    5: (0.0, -3.9533e-02, 4.5407e-02, 1.3414e-02, -1.7404e-02, 2.8766e-02, -2.442e-02, 3.8953e-03),
    6: (0.0, -2.806e-01, 1.4223e-02, 6.2107e-02, -6.0593e-02, 5.7732e-03, 5.7552e-02, -4.1778e-02),
    7: (0.0, -2.2908e-01, 5.3218e-02, -3.6985e-03, 5.3853e-03, 2.5471e-03, -5.1965e-04, 2.7769e-04),
    8: (1.6542, 4.5729e-02, -3.1171e-02, -7.5957e-03, -7.9603e-03, 1.0636e-03, 4.8293e-03, 2.6509e-03),
    9: (-2.3784, -6.4976e-02, 9.134e-04, -1.4212e-03, -4.4904e-03, -4.3892e-04, 4.6265e-04, 3.1612e-04),
    10: (0.0, -4.0861e-02, 1.1557e-02, -1.7773e-03, -9.7843e-04, 7.6569e-05, 7.9874e-05, -1.5202e-05),
    11: (0.0, 1.5127e-02, -1.1891e-03, -2.5835e-04, -1.8658e-04, -1.7946e-05, 9.5479e-06, 5.9978e-06),
    12: (-7.2924, -4.8089e-02, 3.2088e-03, 7.8928e-04, -3.5423e-05, -8.9038e-06, -1.6798e-06, 1.0489e-06),
    13: (-11.978, -3.6125e-02, 5.5494e-03, -3.7752e-04, -2.601e-05, 9.3413e-07, 4.7708e-07, -3.0097e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10353181B1/embodiment-2")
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
