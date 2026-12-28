"""US9804364B2/example-9: miniature camera lens, 6 elements, 6.685 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.685 / 2.4
HALF_FIELD = 41.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-19.54, 1.25, (1.5438, 55.57)),  # 1
    (-21.941, 0.371, None),
    (INF, -0.12, None),  # 3: stop
    (5.856, 0.978, (1.5438, 55.57)),
    (-5.854, 0.372, None),  # 5
    (15.43, 0.53, (1.6349, 23.97)),
    (3.5, 0.471, None),
    (5.573, 0.61, (1.5346, 56.16)),
    (15.367, 0.903, None),
    (-3.175, 1.397, (1.5346, 56.16)),  # 10
    (-2.001, 0.08, None),
    (6.898, 1.889, (1.5346, 56.16)),
    (2.3, 1.3, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.672, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.974e-04, 1.203e-05, 6.17e-06, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 5.114e-03, -1.456e-03, 4.042e-04, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.29e-05, -3.931e-03, 7.606e-04, -1.127e-04, 0.0, 0.0, 0.0),
    5: (0.0, -1.257e-05, -3.741e-03, 6.957e-04, -7.286e-05, 0.0, 0.0, 0.0),
    6: (0.0, -4.89e-03, 1.004e-03, -2.249e-05, 2.79e-05, 0.0, 0.0, 0.0),
    7: (0.0, -1.782e-02, 5.336e-03, -1.158e-03, 9.874e-05, 0.0, 0.0, 0.0),
    8: (0.0, -1.191e-02, -1.045e-04, 1.854e-04, -2.064e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.199e-03, -1.103e-03, 1.201e-04, 9.121e-06, 0.0, 0.0, 0.0),
    10: (0.0, 1.403e-02, 1.664e-04, 1.351e-04, -1.018e-05, 0.0, 0.0, 0.0),
    11: (-2.238, -7.112e-03, 7.637e-04, 8.531e-05, 1.001e-06, -8.131e-07, 0.0, 0.0),
    12: (0.0, -1.358e-02, 9.039e-04, -1.517e-05, -4.125e-06, 2.944e-07, -2.973e-09, -1.458e-10),
    13: (-5.091, -6.343e-03, 4.707e-04, -2.652e-05, 8.36e-07, -1.546e-08, 1.423e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9804364B2/example-9")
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
