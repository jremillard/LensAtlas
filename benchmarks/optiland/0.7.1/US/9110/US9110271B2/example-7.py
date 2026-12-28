"""US9110271B2/example-7: miniature camera lens, 7 elements, 3.452 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.452 / 2.01
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (2.409, 0.531, (1.5438, 55.57)),
    (-7.584, 0.02, None),
    (3.487, 0.29, (1.6349, 23.97)),
    (1.921, 0.36, None),  # 5
    (-21.075, 0.509, (1.5346, 56.16)),
    (-3.212, 0.025, None),
    (-9.795, 0.3, (1.6349, 23.97)),
    (47.382, 0.204, None),
    (-1.594, 0.554, (1.5346, 56.16)),  # 10
    (-0.855, 0.026, None),
    (3.668, 0.317, (1.6349, 23.97)),
    (2.395, 0.131, None),
    (2.8544, 0.43, (1.5346, 56.16)),
    (1.0356, 0.4, None),  # 15
    (INF, 0.21, (1.564, 51.3)),
    (INF, 0.589, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.534e-04, -2.111e-02, 3.737e-02, -5.338e-02, 0.0, 0.0, 0.0),
    3: (0.0, -1.764e-03, 6.379e-02, -1.818e-01, 5.655e-02, 0.0, 0.0, 0.0),
    4: (0.0, -1.274e-01, 1.52e-01, -2.428e-01, 6.957e-02, 0.0, 0.0, 0.0),
    5: (0.0, -1.846e-01, 1.112e-01, -1.432e-01, 2.448e-02, 0.0, 0.0, 0.0),
    6: (0.0, -5.965e-02, -8.22e-02, 1.301e-02, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -8.331e-02, -4.934e-02, 1.734e-02, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.701e-01, 2.576e-02, -7.037e-03, 2.402e-03, 0.0, 0.0, 0.0),
    9: (0.0, -1.195e-01, 4.895e-02, -3.118e-02, 1.489e-02, 0.0, 0.0, 0.0),
    10: (0.0, 8.022e-02, 5.987e-02, -4.834e-03, -3.066e-03, 0.0, 0.0, 0.0),
    11: (-2.79, -9.767e-02, 8.116e-02, 1.606e-02, -9.396e-03, -2.518e-03, 8.407e-04, 0.0),
    12: (0.0, -4.089e-02, -1.783e-02, 4.733e-03, -1.866e-03, 3.97e-04, 0.0, 0.0),
    13: (0.0, -7.313e-02, -6.54e-03, 1.498e-03, -2.527e-05, 6.254e-05, -1.195e-05, 0.0),
    14: (0.0, -1.26e-01, 2.021e-02, 1.023e-03, -5.93e-04, 3.388e-05, 3.746e-06, -3.57e-07),
    15: (-5.955, -7.527e-02, 2.177e-02, -3.616e-03, 2.765e-04, -1.611e-05, 1.267e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110271B2/example-7")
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
