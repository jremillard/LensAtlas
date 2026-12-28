"""US9804364B2/example-3: miniature camera lens, 6 elements, 6.805 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.805 / 2.44
HALF_FIELD = 41.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-300.0, 1.5, (1.5438, 55.57)),  # 1
    (-4.578, 0.1, None),
    (INF, 0.106, None),  # 3: stop
    (66.236, 0.866, (1.5438, 55.57)),
    (-6.072, 0.04, None),  # 5
    (9.53, 0.6, (1.6142, 25.58)),
    (3.046, 0.874, None),
    (8.116, 0.7, (1.6142, 25.58)),
    (6.3, 0.509, None),
    (-14.45, 1.624, (1.5346, 56.16)),  # 10
    (-1.955, 0.518, None),
    (-30.32, 1.12, (1.5346, 56.16)),
    (2.3, 1.3, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.258, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.71e-03, 3.122e-04, 3.423e-05, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 1.722e-02, -3.538e-03, 6.446e-04, 0.0, 0.0, 0.0, 0.0),
    4: (99.0, 1.307e-02, -5.675e-03, 8.075e-04, -9.706e-05, 0.0, 0.0, 0.0),
    5: (8.917, 5.277e-03, -6.442e-03, 1.844e-03, -1.06e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.627e-03, -1.321e-03, -8.583e-04, 6.041e-04, -8.317e-05, 0.0, 0.0),
    7: (-2.635, -4.199e-03, 5.108e-03, -2.301e-03, 5.242e-04, -4.585e-05, 0.0, 0.0),
    8: (0.0, -1.962e-02, 7.366e-05, 7.34e-04, -1.023e-04, 3.112e-06, 0.0, 0.0),
    9: (0.0, -1.477e-02, -1.939e-04, 2.086e-04, -1.163e-05, -1.405e-07, 0.0, 0.0),
    10: (0.0, 1.872e-03, 2.391e-04, -2.796e-04, 5.937e-05, -3.91e-06, 0.0, 0.0),
    11: (-3.259, -1.35e-02, 2.921e-03, -5.382e-04, 8.817e-05, -5.129e-06, -1.003e-07, 1.194e-08),
    12: (0.0, -1.114e-02, 8.816e-04, -1.528e-05, 4.032e-08, -4.031e-08, 2.154e-09, -3.03e-11),
    13: (-6.036, -8.849e-03, 9.264e-04, -7.625e-05, 3.597e-06, -8.904e-08, 9.13e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9804364B2/example-3")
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
