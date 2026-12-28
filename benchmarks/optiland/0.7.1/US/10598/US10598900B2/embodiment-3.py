"""US10598900B2/embodiment-3: miniature camera lens, 6 elements, 3.996 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.996 / 2.2
HALF_FIELD = 44.96

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (3.425, 0.26, (1.64, 60.08)),
    (8.115, 0.03, None),
    (1.701, 0.238, (1.6713, 19.24)),
    (1.599, 0.398, None),  # 5
    (-20.118, 0.23, (1.6713, 19.24)),
    (7.849, 0.05, None),
    (4.332, 0.636, (1.5352, 56.09)),
    (-5.529, 0.793, None),
    (11.701, 0.514, (1.5352, 56.09)),  # 10
    (-2.526, 0.902, None),
    (-1.734, 0.3, (1.5352, 56.09)),
    (6.679, 0.145, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (3.3321, 5.6908e-02, -2.8906e-02, 3.7481e-02, 1.606e-02, -1.0618e-02, 1.9718e-02, 0.0),
    3: (-128.32, 5.6693e-02, -1.3229e-02, 5.5291e-02, 3.1572e-02, -2.4816e-02, -3.2351e-02, 7.0309e-02),
    4: (-1.3209, -1.0433e-01, 1.9706e-02, 2.176e-02, -2.5576e-02, -9.4703e-04, 8.1603e-03, -4.6293e-03),
    5: (0.0, -1.1774e-01, -1.9649e-02, 1.4323e-02, -5.899e-03, -7.5742e-03, -1.9695e-03, 2.281e-04),
    6: (0.0, -2.805e-02, -1.7135e-02, -7.952e-03, -2.0506e-04, -3.9491e-05, 3.0573e-05, 3.4037e-03),
    7: (35.783, -6.9149e-02, 1.5676e-02, 7.2163e-03, -1.3555e-02, 5.3292e-03, -1.2808e-03, 0.0),
    8: (-4.0096, -7.9174e-02, 4.0319e-02, -3.7601e-03, -7.9796e-04, 6.5868e-04, -2.6308e-04, 1.8212e-04),
    9: (-5.6493, -5.841e-02, -7.2864e-03, -4.9873e-04, 2.4374e-03, -9.6439e-04, 2.2303e-04, 4.6933e-04),
    10: (36.268, -2.6743e-02, 5.2179e-03, -3.7022e-03, 1.2997e-04, -3.0502e-06, 7.3089e-06, -1.4437e-06),
    11: (-0.4577, 2.6452e-02, 6.7458e-03, -2.1442e-03, 2.2058e-04, -5.8813e-06, -3.6707e-07, 4.9676e-08),
    12: (-3.1339, -3.0696e-02, 6.965e-03, 8.9448e-05, -6.8246e-05, -5.8263e-06, 1.3942e-06, -5.3748e-08),
    13: (3.4265, -2.7461e-02, 2.9156e-03, -2.3769e-04, 6.112e-06, -4.7059e-06, 8.1699e-07, -4.112e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10598900B2/embodiment-3")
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
