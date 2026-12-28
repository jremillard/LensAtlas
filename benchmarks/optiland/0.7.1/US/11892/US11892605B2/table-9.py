"""US11892605B2/table-9: camera lens, 6 elements, 11.6 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.6 / 2.23
HALF_FIELD = 32.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -2.882, None),  # 1: stop
    (8.706, 0.888, (1.5444, 55.82)),
    (-6.089, 0.03, None),
    (10.203, 0.355, (1.64, 23.54)),
    (6.003, 0.191, None),  # 5
    (-6.317, 0.453, (1.5444, 55.82)),
    (170.295, 0.281, None),
    (156.183, 0.32, (1.64, 23.54)),
    (18.706, 0.556, None),
    (6.605, 0.95, (1.5444, 55.82)),  # 10
    (-19.303, 5.778, None),
    (-17.372, 2.304, (1.5444, 55.82)),
    (9.034, 1.193, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-5.9344, -3.1352e-03, -4.5357e-04, -8.4971e-05, 2.9214e-05, -1.6505e-06, -1.28e-06, 3.3265e-07, -3.2807e-08, 1.201e-09),
    3: (-1.9403, 4.2687e-03, 3.5287e-04, -5.9908e-04, 1.9188e-04, -4.0253e-05, 5.6241e-06, -4.9339e-07, 2.4078e-08, -4.8773e-10),
    4: (-99.0, -7.2129e-03, -3.5201e-03, 2.8003e-03, -1.1862e-03, 2.9998e-04, -4.4813e-05, 3.8424e-06, -1.705e-07, 2.8497e-09),
    5: (-19.725, -7.5772e-03, -1.9624e-03, 1.2612e-03, -4.0339e-04, 9.1719e-05, -1.3515e-05, 1.1821e-06, -5.5099e-08, 1.0818e-09),
    6: (-1.3091, 3.6851e-02, -9.2486e-03, 2.1527e-03, -2.6708e-04, 1.855e-05, -4.3274e-06, 1.1868e-06, -1.4133e-07, 6.1522e-09),
    7: (99.0, 1.6275e-02, -5.3941e-03, 1.7004e-03, -4.2331e-04, 7.7239e-05, -8.6607e-06, 4.0763e-07, 0.0, 0.0),
    8: (99.0, -1.767e-02, 1.1451e-02, -3.3323e-03, 6.1135e-04, -6.4473e-05, 3.0928e-06, -2.4798e-08, 0.0, 0.0),
    9: (-15.287, -2.0348e-02, 1.2031e-02, -3.4794e-03, 6.9581e-04, -9.3342e-05, 7.4144e-06, -2.5192e-07, 0.0, 0.0),
    10: (3.6999, -9.8456e-03, 2.4054e-03, -4.6384e-04, 7.6136e-05, -9.2375e-06, 7.2515e-07, -3.2363e-08, 2.5296e-10, -2.8164e-21),
    11: (9.1187, 1.8761e-03, 5.3112e-06, 1.9787e-04, -4.9621e-05, 8.8157e-06, -7.99e-07, 2.6721e-08, 0.0, 0.0),
    12: (5.5064, -4.404e-03, 1.8296e-04, -1.2216e-05, 9.0748e-07, -4.1157e-08, 1.193e-09, -1.5905e-11, 0.0, 0.0),
    13: (-8.8, -2.4424e-03, 1.61e-04, -1.0754e-05, 5.6414e-07, -2.1487e-08, 5.5715e-10, -9.2535e-12, 8.8975e-14, -3.7642e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11892605B2/table-9")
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
