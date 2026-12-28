"""US10551592B2/embodiment-2: miniature camera lens, 6 elements, 4.071 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.071 / 2.2
HALF_FIELD = 43.625

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (2.551, 0.34, (1.618, 63.4)),
    (8.476, 0.035, None),
    (2.032, 0.23, (1.6713, 19.24)),
    (1.709, 0.428, None),  # 5
    (-34.285, 0.23, (1.8081, 22.76)),
    (9.312, 0.05, None),
    (6.537, 0.695, (1.5352, 56.09)),
    (-5.153, 0.694, None),
    (11.138, 0.559, (1.5352, 56.09)),  # 10
    (-2.438, 0.835, None),
    (-1.66, 0.3, (1.5352, 56.09)),
    (6.652, 0.145, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.50558, 2.4792e-02, -1.144e-02, 2.5605e-02, 7.957e-03, -1.8003e-02, 1.5269e-02, 0.0),
    3: (-150.0, 3.6743e-02, -4.4194e-03, 3.169e-02, 2.1602e-02, -1.9685e-02, -4.0033e-02, 4.5254e-02),
    4: (-0.41832, -8.4292e-02, 2.1338e-02, 2.9663e-02, -2.4356e-02, -1.0929e-02, 3.1849e-03, 6.2903e-04),
    5: (0.0, -9.0264e-02, -8.3145e-03, 2.5529e-02, -1.0308e-02, -1.2536e-02, -4.0896e-03, 3.4551e-03),
    6: (0.0, -5.3321e-02, -1.3244e-02, -5.0609e-03, -4.5103e-03, -4.6862e-03, 3.9503e-04, 5.1694e-03),
    7: (50.146, -7.21e-02, 1.8459e-02, 4.6291e-03, -1.3229e-02, 5.7083e-03, -6.6681e-04, 0.0),
    8: (2.152, -7.703e-02, 4.0318e-02, -4.0442e-03, -9.7838e-04, 5.9369e-04, -2.7656e-04, 1.5575e-04),
    9: (-0.82304, -6.1752e-02, -5.9462e-03, -3.7124e-04, 1.9164e-03, -1.2793e-03, 7.7947e-05, 4.3123e-04),
    10: (32.018, -3.4311e-02, 5.8425e-03, -3.89e-03, 1.6916e-04, 1.0539e-05, 8.6825e-06, -2.325e-06),
    11: (-0.42433, 2.3918e-02, 6.7432e-03, -2.0717e-03, 2.3381e-04, -4.9145e-06, -3.9871e-07, -5.5149e-08),
    12: (-2.9499, -3.1787e-02, 7.261e-03, 9.9391e-05, -6.9815e-05, -6.1146e-06, 1.3753e-06, -5.0136e-08),
    13: (3.3781, -2.741e-02, 2.816e-03, -2.2895e-04, 6.6486e-06, -4.7023e-06, 8.1458e-07, -4.1512e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10551592B2/embodiment-2")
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
