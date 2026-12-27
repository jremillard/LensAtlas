"""US9261673B2/example-1: camera lens, 7 elements, 11.91 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 11.91 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.933, 1.07, (1.5346, 56.1)),  # 1
    (-930.893, -0.035, None),
    (INF, 0.112, None),  # 3: stop
    (18.923, 0.311, (1.6355, 24)),
    (5.803, 0.113, None),  # 5
    (9.618, 1.053, (1.5346, 56.1)),
    (-26.477, 1.108, None),
    (-4.816, 1.452, (1.5346, 56.1)),
    (-4.88, 0.1, None),
    (-20.892, 1.258, (1.6355, 24)),  # 10
    (-16.143, 1.269, None),
    (10.109, 1.086, (1.6355, 24)),
    (5.202, 0.858, None),
    (6.128, 1.015, (1.5346, 56.1)),
    (3.566, 0.7, None),  # 15
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 1.693, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.258e-03, -1.716e-04, -8.402e-05, 7.188e-06, -1.727e-07, -5.544e-08, -4.827e-09),
    2: (0.0, 1.813e-02, -1.657e-02, 5.66e-03, -9.632e-04, 3.919e-05, 9.322e-06, -9.282e-07),
    4: (0.0, 2.004e-02, -2.109e-02, 7.483e-03, -1.366e-03, 7.946e-05, 1.008e-05, -1.275e-06),
    5: (0.0, 1.328e-02, -1.197e-02, 2.756e-03, -3.323e-04, 9.334e-06, 1.543e-06, 6.238e-09),
    6: (0.0, 1.412e-02, -7.356e-03, 1.464e-03, -1.635e-04, 9.896e-06, 3.578e-07, -7.427e-08),
    7: (0.0, -4.229e-03, -6.81e-04, 2.136e-04, -1.64e-05, -8.553e-07, -3.664e-07, 1.57e-08),
    8: (0.0, -7.525e-03, 4.344e-04, 1.46e-04, -4.222e-05, -2.416e-07, 2.207e-07, 2.681e-08),
    9: (0.0, -1.153e-03, 4.237e-04, -3.266e-06, 1.184e-06, -1.703e-06, 6.357e-08, 2.051e-08),
    10: (0.0, -2.682e-03, -4.429e-04, -8.312e-05, 2.024e-06, -9.278e-07, -1.69e-08, 5.362e-09),
    11: (0.0, -2.77e-03, -5.065e-04, 7.597e-06, -1.21e-06, 3.92e-08, 4.009e-09, -4.901e-11),
    12: (0.0, -7.263e-03, -2.582e-06, -1.576e-06, 3.658e-07, 1.955e-08, 6.544e-10, -1.041e-10),
    13: (0.0, -7.953e-03, 1.117e-04, 1.769e-06, -1.619e-07, 1.22e-09, -7.531e-11, 1.176e-12),
    14: (0.0, -1.499e-02, 4.386e-04, 4.879e-07, 1.022e-07, -2.511e-09, -4.879e-10, 6.044e-12),
    15: (-5.275, -7.965e-03, 3.077e-04, -7.619e-06, 1.795e-07, 8.605e-09, -5.893e-10, 8.607e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261673B2/example-1")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
