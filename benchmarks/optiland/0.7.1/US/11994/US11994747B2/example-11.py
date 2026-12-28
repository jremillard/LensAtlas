"""US11994747B2/example-11: miniature camera lens, 9 elements, 5.98 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.98 / 2
HALF_FIELD = 38.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.386, 0.793, (1.5443, 55.9)),  # 1: stop
    (21.681, 0.031, None),
    (4.805, 0.259, (1.6707, 19.2)),
    (3.144, 0.372, None),
    (49.604, 0.27, (1.6707, 19.2)),  # 5
    (25.799, 0.251, None),
    (22.357, 0.413, (1.5443, 55.9)),
    (-31.487, 0.056, None),
    (-128.543, 0.268, (1.5443, 55.9)),
    (95.004, 0.231, None),  # 10
    (-27.879, 0.721, (1.5443, 55.9)),
    (-57.447, 0.26, None),
    (-3.091, 0.264, (1.6707, 19.2)),
    (-2.725, 0.055, None),
    (5.029, 0.661, (1.5443, 55.9)),  # 15
    (13.003, 0.566, None),
    (-99.572, 0.512, (1.5443, 55.9)),
    (2.674, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.674, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.2478, 1.672e-03, 8.46e-04, -2.214e-03, 2.232e-03, -1.291e-03, 3.922e-04, -5.444e-05),
    2: (0.0, -4.078e-02, 5.744e-02, -5.922e-02, 4.376e-02, -2.07e-02, 5.438e-03, -6.013e-04),
    3: (-8.718, -4.056e-02, 2.619e-02, -1.47e-02, 8.725e-03, -4.446e-03, 1.369e-03, -1.647e-04),
    4: (-8.954, 1.93e-02, -3.676e-02, 3.78e-02, -3.128e-02, 1.674e-02, -4.904e-03, 6.318e-04),
    5: (0.0, 1.788e-02, -7.358e-03, -3.67e-03, 2.862e-03, 5.423e-03, -3.985e-03, 6.815e-04),
    6: (0.0, 1.201e-02, -3.302e-03, 4.291e-03, -6.777e-03, 1.213e-02, -4.738e-03, 3.147e-04),
    7: (0.0, -5.074e-02, 3.055e-02, -5.034e-02, 3.753e-02, -1.648e-02, 6.541e-03, -1.447e-03),
    8: (0.0, -1.767e-02, -2.087e-02, -1.677e-02, 1.276e-02, 2.375e-04, -1.449e-03, 9.538e-05),
    9: (0.0, 4.357e-02, -7.688e-02, 2.368e-02, -1.254e-03, 3.842e-04, -5.582e-04, -4.745e-05),
    10: (0.0, 1.95e-02, -4.806e-02, 8.474e-03, 1.101e-03, 1.936e-04, -5.811e-04, 1.593e-04),
    11: (0.0, -3.284e-02, 4.45e-03, -1.375e-02, 1.761e-04, 1.361e-03, 3.857e-04, -1.398e-04),
    12: (0.0, -9.148e-02, 4.263e-02, -1.177e-02, -5.886e-04, 1.414e-03, -3.502e-04, 2.847e-05),
    13: (0.09996, -5.575e-02, 3.385e-02, -9.831e-03, 2.768e-03, -5.122e-04, 4.905e-05, -2.242e-06),
    14: (-2.831, -1.661e-02, 2.476e-03, -2.27e-03, 1.792e-03, -3.559e-04, 1.896e-05, 3.063e-07),
    15: (0.0, -8.883e-03, -1.238e-02, 3.741e-03, -7.348e-04, 5.811e-05, 4.997e-06, -7.86e-07),
    16: (0.0, 8.89e-03, -4.315e-03, 2.446e-04, 7.856e-05, -1.499e-05, 9.926e-07, -2.424e-08),
    17: (0.0, -6.408e-02, 1.744e-02, -1.969e-03, 8.481e-05, 1.574e-06, -2.449e-07, 5.566e-09),
    18: (-9.129, -3.843e-02, 9.946e-03, -1.856e-03, 2.171e-04, -1.523e-05, 5.898e-07, -9.641e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11994747B2/example-11")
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
