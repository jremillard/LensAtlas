"""US11314057B2/embodiment-2: miniature camera lens, 6 elements, 3.338 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.338 / 1.9
HALF_FIELD = 38.715

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.251, None),  # 1: stop
    (1.626, 0.584, (1.5457, 55.95)),
    (2.531, 0.052, None),
    (2.591, 0.181, (1.6664, 20.4)),
    (2.494, 0.171, None),  # 5
    (12.811, 0.334, (1.5457, 55.95)),
    (12.693, 0.101, None),
    (21.157, 0.247, (1.6664, 20.4)),
    (6.977, 0.107, None),
    (-11.115, 0.643, (1.5457, 55.95)),  # 10
    (-1.128, 0.898, None),
    (-9.077, 0.198, (1.5137, 56.26)),
    (1.709, 0.348, None),
    (INF, 0.21, (1.5183, 64.17)),
    (INF, 0.416, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.14671, 1.3346e-03, 4.7315e-02, -1.375e-01, 3.3177e-01, -3.8213e-01, 2.2389e-01, -4.9425e-02),
    3: (-17.281, -1.7251e-01, 4.3377e-01, -4.5609e-01, 4.462e-01, -2.9046e-01, -2.2141e-01, -1.0484e-01),
    4: (-7.0262, -3.3753e-01, 6.825e-01, -4.3104e-01, -1.9818e-02, 7.5382e-02, -1.9883e-01, -2.6116e-01),
    5: (-3.2477, -1.525e-01, 5.8429e-01, -8.7615e-01, 1.5195e+00, -2.1994e+00, 1.7653e+00, -5.7909e-01),
    6: (184.74, -1.431e-01, -7.0152e-02, 2.4084e-01, -1.0982e+00, 1.5444e+00, -1.0569e+00, -1.4184e-01),
    7: (62.483, -2.4447e-01, -2.6299e-01, 1.2619e+00, -2.8068e+00, 2.5877e+00, -1.0998e+00, 1.3262e-01),
    8: (-789.99, -4.4465e-01, 1.303e-01, 1.3238e-01, 4.6806e-01, -2.1157e+00, 2.0785e+00, -5.8304e-01),
    9: (29.109, -2.7948e-01, 2.3218e-02, 3.2045e-01, -4.1727e-01, 1.8191e-01, -2.6111e-02, 9.0659e-04),
    10: (79.257, -1.7349e-02, -8.3243e-02, -5.27e-02, 3.2387e-01, -3.8506e-01, 1.612e-01, -1.6299e-02),
    11: (-1.5803, -4.0208e-02, -1.4807e-02, -9.9822e-02, 1.484e-01, -9.4929e-02, 1.859e-02, 1.7086e-04),
    12: (31.71, -2.837e-01, 1.0892e-01, 2.5165e-03, -1.6007e-02, 4.2677e-03, -5.6616e-04, -4.1261e-05),
    13: (-8.0711, -1.8322e-01, 1.0698e-01, -4.51e-02, 1.3613e-02, -2.6813e-03, 2.7359e-04, -9.4489e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314057B2/embodiment-2")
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
