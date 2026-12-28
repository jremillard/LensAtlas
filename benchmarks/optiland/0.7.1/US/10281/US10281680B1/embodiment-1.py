"""US10281680B1/embodiment-1: miniature camera lens, 6 elements, 4.454 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.454 / 2.2
HALF_FIELD = 41.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.25, None),  # 1: stop
    (1.752, 0.567, (1.5439, 55.95)),
    (18.258, 0.066, None),
    (8.699, 0.279, (1.6448, 22.44)),
    (3.177, 0.504, None),  # 5
    (-28.933, 0.277, (1.713, 53.87)),
    (-6.819, 0.372, None),
    (-3.941, 0.374, (1.6355, 23.97)),
    (-10.391, 0.329, None),
    (3.592, 0.659, (1.713, 53.87)),  # 10
    (-14.321, 0.655, None),
    (-1.333, 0.319, (1.5352, 56.12)),
    (-8.815, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.24, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.29717, 4.3739e-03, 7.2236e-04, -2.6939e-02, 1.6002e-03, 4.6189e-03, 1.7083e-02, -2.2898e-02),
    3: (155.33, -1.1407e-01, 1.1595e-01, -4.1176e-02, -5.0109e-02, 5.1075e-03, 1.4508e-02, -5.7612e-03),
    4: (45.101, -1.4383e-01, 2.0244e-01, -6.1762e-02, -4.5683e-02, -6.7206e-03, 1.5708e-02, 5.5762e-03),
    5: (4.5735, -6.1669e-02, 1.0058e-01, -2.6182e-02, 3.0071e-03, -4.2448e-02, 4.177e-02, -1.1144e-02),
    6: (0.0, -1.0966e-01, -2.2438e-02, -1.03e-02, -1.656e-02, 5.0702e-02, 1.5389e-03, -7.9291e-03),
    7: (-14.927, -9.0781e-02, -3.9244e-02, 1.1182e-02, 1.9336e-02, -1.0354e-02, 5.2972e-03, 2.0936e-03),
    8: (-41.652, -1.0874e-01, 7.5045e-02, -1.2368e-02, -1.1674e-03, 1.5401e-03, -1.5168e-03, 3.275e-04),
    9: (-8.9428, -1.1403e-01, 6.1582e-02, -2.0745e-03, -2.3204e-03, -3.18e-04, 1.2679e-04, 2.6325e-06),
    10: (-1.1958, -6.9783e-02, 2.6929e-03, 3.4443e-04, -9.0668e-04, 6.039e-04, -1.8913e-04, 2.1978e-05),
    11: (0.0, 2.4293e-02, -2.9137e-02, 8.9826e-03, -1.5641e-03, 1.7356e-04, -1.5131e-05, 7.3669e-07),
    12: (-1.9323, 2.1875e-02, -1.5763e-02, 5.809e-03, -9.9116e-04, 8.9574e-05, -4.2338e-06, 8.4539e-08),
    13: (-5.0091, 6.5796e-03, -8.0795e-03, 2.6527e-03, -5.138e-04, 5.244e-05, -2.6779e-06, 5.9184e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10281680B1/embodiment-1")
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
