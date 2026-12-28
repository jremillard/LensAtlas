"""US11287612B2/embodiment-2: miniature camera lens, 6 elements, 3.669 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.669 / 2.6
HALF_FIELD = 41.14

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (13.454, 0.333, (1.5439, 55.95)),
    (-24.922, 0.066, None),
    (26.975, 0.581, (1.5439, 55.95)),
    (-1.86, 0.724, None),  # 5
    (-1.749, 0.412, (1.5843, 28.25)),
    (-0.955, 0.05, None),
    (-1.42, 0.28, (1.6713, 19.24)),
    (2.17, 0.109, None),
    (1.615, 0.796, (1.6509, 21.52)),  # 10
    (-6.647, 0.609, None),
    (16.801, 0.35, (1.5672, 37.49)),
    (1.457, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.198, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -6.605e-02, 6.5814e-02, -2.4471e-01, 3.5203e-01, -8.2208e-02, 8.1934e-02, -3.3891e-01, 0.0, 0.0),
    3: (0.0, 4.5614e-02, 7.8402e-02, -2.2451e-01, 2.1907e-01, 7.0896e-01, 1.7542e-01, -9.7866e-03, 0.0, 0.0),
    4: (0.0, -2.8508e-03, -3.6712e-02, -1.3398e-01, -1.6452e-01, 1.1313e+00, -7.1673e-02, 2.8496e-02, 0.0, 0.0),
    5: (0.0, -9.7755e-02, -9.815e-03, -1.5403e-01, 4.8141e-01, -6.1637e-01, 3.6524e-02, 4.3189e-01, 0.0, 0.0),
    6: (-0.67794, -2.3502e-01, 2.963e-01, -1.3064e-01, 4.1963e-01, -5.2966e-01, 2.7927e-01, -5.8983e-02, 0.0, 0.0),
    7: (-4.7567, -1.2503e-01, 1.777e-02, 1.6049e-02, -2.866e-02, -1.0424e-02, 1.0963e-01, -6.4292e-02, 0.0, 0.0),
    8: (-11.069, 2.6098e-02, 8.5111e-02, -3.6342e-01, 4.2152e-01, -4.9705e-01, 3.5295e-01, -1.0376e-01, 0.0, 0.0),
    9: (0.0, -4.3536e-01, 4.6307e-01, -2.2836e-01, -8.7867e-02, 1.5888e-01, -7.5457e-02, 1.3465e-02, 0.0, 0.0),
    10: (0.0, -2.9046e-01, 1.5884e-01, -9.7492e-02, 3.2837e-02, -4.4655e-04, -4.6288e-03, 9.3103e-04, 0.0, 0.0),
    11: (5.1698, 1.4333e-01, -7.5904e-02, -3.1436e-02, 4.1481e-02, -1.5632e-02, 2.6724e-03, -1.7741e-04, 0.0, 0.0),
    12: (0.0, -2.3474e-01, 1.1642e-01, 1.0442e-01, -1.8817e-01, 1.068e-01, -3.0618e-02, 4.8068e-03, -3.9466e-04, 1.3262e-05),
    13: (-5.0957, -1.9349e-01, 1.3093e-01, -3.2422e-02, -1.1404e-02, 9.9045e-03, -2.9439e-03, 4.6118e-04, -3.8179e-05, 1.3242e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287612B2/embodiment-2")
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
