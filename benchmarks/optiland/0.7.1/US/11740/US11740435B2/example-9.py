"""US11740435B2/example-9: miniature camera lens, 9 elements, 6.27 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.27 / 2.1
HALF_FIELD = 35.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.446, 0.55, (1.5443, 55.9)),  # 1: stop
    (2.45, 0.069, None),
    (2.504, 0.641, (1.5443, 55.9)),
    (-202.701, 0.035, None),
    (7.346, 0.247, (1.6707, 19.2)),  # 5
    (3.416, 0.5, None),
    (20.828, 0.354, (1.5443, 55.9)),
    (14.733, 0.06, None),
    (29.485, 0.425, (1.5443, 55.9)),
    (19.126, 0.213, None),  # 10
    (-14.973, 0.293, (1.5443, 55.9)),
    (-6.087, 0.044, None),
    (-15.669, 0.519, (1.5443, 55.9)),
    (-21.521, 0.231, None),
    (4.538, 0.463, (1.6707, 19.2)),  # 15
    (4.768, 0.413, None),
    (4.1, 0.994, (1.5443, 55.9)),
    (2.2, 0.35, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.859, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.8149, 3.818e-04, 4.117e-03, -7.573e-03, 6.882e-03, -3.537e-03, 8.21e-04, -7.362e-05),
    2: (-2.756, -3.057e-02, -9.231e-03, -2.911e-04, 1.29e-03, -3.617e-04, 6.122e-04, -1.687e-04),
    3: (-0.2272, -4.826e-02, -1.488e-02, 2.002e-03, 3.445e-04, 1.818e-03, -3.334e-04, -2.545e-05),
    4: (0.0, -4.128e-04, -9.699e-03, 5.904e-04, 3.675e-03, -1.988e-03, 4.036e-04, 1.212e-05),
    5: (-1.055, 2.236e-03, 6.977e-03, -8.36e-03, 4.561e-03, -3.747e-03, 1.713e-03, -2.507e-04),
    6: (-0.7761, 1.759e-03, 1.334e-02, -7.436e-03, -2.19e-04, 5.626e-04, 6.45e-05, -5.177e-05),
    7: (0.0, -1.86e-02, -1.703e-02, 9.11e-03, -3.921e-03, -1.396e-03, 1.428e-03, -3.294e-04),
    8: (0.0, -5.207e-02, -1.197e-02, -2.935e-05, 9.569e-04, 9.725e-04, -1.971e-04, -5.198e-05),
    9: (0.0, -5.993e-02, 3.454e-03, 1.788e-03, 2.24e-03, -5.125e-04, 4.245e-05, -6.162e-05),
    10: (0.0, -4.72e-02, -1.167e-02, 1.614e-02, -7.805e-03, 1.98e-03, -2.577e-04, 1.527e-05),
    11: (0.0, -5.921e-02, 1.122e-03, -1.486e-05, 2.112e-03, -4.371e-04, 5.577e-05, -4.949e-06),
    12: (0.0, -2.968e-02, -9.784e-03, 1.762e-02, -7.858e-03, 1.772e-03, -2.335e-04, 2.005e-05),
    13: (0.0, 1.906e-02, -2.146e-02, 8.498e-03, -2.485e-03, 4.482e-04, -7.055e-05, 2.039e-06),
    14: (0.0, 6.705e-04, -1.054e-02, 6.845e-04, 1.131e-03, -2.791e-04, 2.188e-05, -4.447e-07),
    15: (0.0, -1.126e-02, -2.052e-02, 7.748e-03, -1.844e-03, 2.798e-04, -2.187e-05, 6.623e-07),
    16: (-3.396, -1.632e-02, -1.187e-02, 4.44e-03, -8.388e-04, 9.057e-05, -5.208e-06, 1.533e-07),
    17: (-42.14, -5.567e-02, -2.716e-03, 3.654e-03, -6.151e-04, 4.683e-05, -1.635e-06, 1.736e-08),
    18: (-7.66, -3.27e-02, 5.384e-03, -6.203e-04, 4.935e-05, -2.494e-06, 6.54e-08, -5.812e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11740435B2/example-9")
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
