"""US10495855B2/example-6: miniature camera lens, 7 elements, 6.784 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.784 / 2.41
HALF_FIELD = 41.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.551, 0.656, (1.5438, 55.57)),  # 1
    (-19.094, -0.009, None),
    (INF, 0.05, None),  # 3: stop
    (3.42, 0.465, (1.6142, 25.58)),
    (2.777, 0.592, None),  # 5
    (-61.014, 1.211, (1.5346, 56.16)),
    (-3.5, 0.052, None),
    (-7.043, 0.867, (1.6142, 25.58)),
    (20.788, 0.503, None),
    (-3.693, 1.224, (1.5346, 56.16)),  # 10
    (-1.929, 0.053, None),
    (16.832, 0.829, (1.6112, 25.58)),
    (7.928, 0.537, None),
    (6.4006, 1.0, (1.5346, 56.16)),
    (2.3387, 0.8, None),  # 15
    (INF, 0.3, (1.564, 51.3)),
    (INF, 0.773, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.835e-03, -1.993e-03, 7.5e-04, -1.947e-04, 0.0, 0.0, 0.0),
    2: (0.0, 4.028e-03, -3.504e-04, -4.328e-04, -2.621e-05, 0.0, 0.0, 0.0),
    4: (0.0, -1.959e-02, 4.377e-03, -1.64e-03, 7.274e-05, 0.0, 0.0, 0.0),
    5: (0.0, -2.873e-02, 4.153e-03, -1.392e-03, 4.673e-05, 0.0, 0.0, 0.0),
    6: (0.0, -1.476e-03, -1.217e-03, -1.763e-04, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -4.28e-04, -2.006e-03, -2.511e-04, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -2.07e-02, 5.45e-05, -4.224e-04, 5.841e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.648e-02, 1.379e-03, -1.328e-04, 1.979e-05, 0.0, 0.0, 0.0),
    10: (0.0, 1.209e-03, 1.954e-03, -3.294e-05, -4.819e-06, 0.0, 0.0, 0.0),
    11: (-2.602, -1.182e-02, 1.76e-03, 1.226e-04, -1.221e-05, -8.281e-07, 5.965e-08, 0.0),
    12: (0.0, 2.749e-03, -7.283e-04, 3.11e-05, -1.901e-06, 6.359e-08, 0.0, 0.0),
    13: (0.0, -3.373e-03, -1.473e-04, 5.12e-06, -2.92e-07, 2.409e-08, -5.741e-10, 0.0),
    14: (0.0, -1.657e-02, 6.112e-04, 8.132e-06, -9.332e-07, 1.231e-08, 2.203e-10, -4.533e-12),
    15: (-4.83, -8.723e-03, 5.285e-04, -2.169e-05, 5.06e-07, -6.843e-09, 5.44e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10495855B2/example-6")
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
