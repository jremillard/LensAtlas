"""US11754811B2/embodiment-3: miniature camera lens, 8 elements, 8.55 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.55 / 2.2
HALF_FIELD = 24.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.6, None),  # 1: stop
    (2.84, 0.908, (1.5444, 55.82)),
    (33.781, 0.07, None),
    (26.091, 0.273, (1.67, 19.39)),
    (276.995, 0.047, None),  # 5
    (6.44, 0.2, (1.67, 19.39)),
    (2.969, 1.442, None),
    (9.462, 0.25, (1.67, 19.39)),
    (9.284, 0.608, None),
    (6.09, 0.701, (1.5346, 55.7)),  # 10
    (14.343, 0.878, None),
    (-17.736, 0.739, (1.5844, 28.22)),
    (-8.464, 0.501, None),
    (13.013, 0.536, (1.5346, 55.7)),
    (2.777, 0.382, None),  # 15
    (-8.121, 0.35, (1.5346, 55.7)),
    (-8.999, 0.62, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.238, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.19534, 1.0132e-03, 3.8422e-05, 1.8189e-05, -3.2809e-06, -1.0844e-07, 3.9489e-08, -2.4443e-09, 6.257e-11, -5.914e-13),
    3: (30.355, 1.4688e-03, 2.602e-04, -2.4788e-04, 7.89e-05, -1.4476e-05, 1.5413e-06, -9.3362e-08, 2.9805e-09, -3.887e-11),
    4: (90.0, 5.0633e-03, -3.9569e-03, 1.0286e-03, -6.075e-04, 2.5349e-04, -5.0193e-05, 3.7847e-06, 0.0, 0.0),
    5: (-90.0, 3.0703e-03, -4.0189e-03, 3.361e-05, 7.165e-04, -3.0958e-04, 6.3534e-05, -7.2574e-06, 4.0791e-07, 0.0),
    6: (-46.655, -1.3358e-02, 1.3007e-02, -6.735e-03, 3.4132e-03, -1.1045e-03, 1.8669e-04, -1.2676e-05, 0.0, 0.0),
    7: (-3.1396, -1.7981e-02, 2.6767e-02, -1.5318e-02, 9.5149e-03, -5.2912e-03, 2.3918e-03, -7.6424e-04, 1.4584e-04, -1.2166e-05),
    8: (12.816, -1.1692e-02, 2.1082e-03, -9.5063e-05, -7.6131e-05, 8.2987e-05, -1.3755e-05, -1.7105e-08, 0.0, 0.0),
    9: (4.6593, -1.7006e-02, 3.2353e-03, 2.0415e-04, -7.0241e-04, 5.6002e-04, -2.2503e-04, 5.6779e-05, -8.2517e-06, 4.9276e-07),
    10: (-5.6426, -1.4177e-02, 6.4305e-04, 5.3795e-04, -3.2476e-04, 8.4407e-05, -9.3552e-06, 3.3376e-07, 0.0, 0.0),
    11: (-67.386, -1.4832e-02, -2.3721e-03, 1.6526e-03, -7.1212e-04, 1.7511e-04, -2.8406e-05, 2.8413e-06, -1.358e-07, 0.0),
    12: (55.642, -7.6056e-03, -1.0217e-02, 3.92e-03, -1.3626e-03, 3.7314e-04, -7.5468e-05, 8.1021e-06, -2.6657e-07, 0.0),
    13: (2.8158, -1.698e-03, -9.6131e-03, 3.7437e-03, -9.2822e-04, 1.7014e-04, -2.7237e-05, 3.5845e-06, -3.0296e-07, 1.1601e-08),
    14: (-90.0, -8.6758e-02, 2.0619e-02, -8.7738e-03, 4.8082e-03, -1.7156e-03, 3.5949e-04, -4.3452e-05, 2.784e-06, -7.2988e-08),
    15: (-12.052, -5.238e-02, 1.1929e-02, -2.7136e-03, 6.0502e-04, -1.656e-04, 3.2022e-05, -3.3762e-06, 1.783e-07, -3.7159e-09),
    16: (5.5099, -4.9225e-02, 5.0474e-02, -2.3684e-02, 6.6356e-03, -1.276e-03, 1.6616e-04, -1.3556e-05, 6.1447e-07, -1.171e-08),
    17: (5.3747, -3.7187e-02, 3.6281e-02, -1.3867e-02, 2.9898e-03, -4.0667e-04, 3.5762e-05, -1.9752e-06, 6.2261e-08, -8.5148e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11754811B2/embodiment-3")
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
