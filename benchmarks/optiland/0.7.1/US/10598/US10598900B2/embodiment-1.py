"""US10598900B2/embodiment-1: miniature camera lens, 6 elements, 4.367 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.367 / 2.2
HALF_FIELD = 41.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16, None),  # 1: stop
    (2.018, 0.49, (1.5891, 61.25)),
    (23.282, 0.04, None),
    (5.339, 0.23, (1.6613, 20.37)),
    (3.127, 0.298, None),  # 5
    (-4.894, 0.23, (1.6713, 19.24)),
    (-8.16, 0.274, None),
    (12.744, 0.517, (1.5352, 56.09)),
    (25.788, 0.584, None),
    (14.789, 0.581, (1.5352, 56.09)),  # 10
    (-2.254, 0.855, None),
    (-1.749, 0.31, (1.5352, 56.09)),
    (7.209, 0.133, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -3.3321e-03, 1.058e-02, -2.489e-02, 8.647e-03, 7.5419e-03, -5.3828e-03, 0.0),
    3: (0.0, 1.7352e-02, -2.4483e-02, 6.9262e-03, 8.8425e-03, 7.1183e-03, -3.7863e-03, -2.9341e-03),
    4: (4.0968, -1.2077e-02, -2.0928e-02, 2.0158e-02, 1.5382e-02, 1.9125e-05, -3.1501e-03, -1.4729e-03),
    5: (0.0, -5.5418e-02, -1.294e-02, -8.3748e-03, 3.0053e-03, 8.0006e-03, 5.5962e-03, -3.5626e-03),
    6: (13.372, -1.296e-02, 4.5117e-02, -1.8467e-02, 2.0442e-03, 1.636e-03, -4.7762e-05, 2.2572e-03),
    7: (35.342, 6.3127e-03, 7.2389e-02, 2.4196e-02, -1.8394e-02, 1.1173e-03, -3.5086e-03, 2.2741e-03),
    8: (0.0, -9.4247e-02, 3.7427e-02, -1.7271e-03, -5.5262e-04, 7.0987e-04, -2.4163e-04, 6.2999e-05),
    9: (0.0, -9.0736e-02, 8.8607e-03, -3.7324e-03, 2.2236e-03, -5.5535e-04, 1.0841e-04, 8.4727e-05),
    10: (6.9565, -1.7135e-02, 1.4806e-03, -3.0331e-03, 3.0722e-04, 1.3165e-05, 3.1683e-06, 2.9364e-07),
    11: (-0.2936, 3.7903e-02, 3.5574e-03, -2.0688e-03, 2.6457e-04, -1.7443e-06, -3.5962e-07, -1.8153e-07),
    12: (-3.8673, -3.7254e-02, 7.592e-03, 9.6748e-05, -6.8713e-05, -6.6451e-06, 1.258e-06, -3.9798e-08),
    13: (3.9815, -2.9138e-02, 3.4482e-03, -2.5855e-04, 3.8974e-06, -4.6562e-06, 8.3661e-07, -4.0576e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10598900B2/embodiment-1")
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
