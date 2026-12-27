"""US9958656B2/example-12: wide-angle lens, 15 elements, 7.2 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 7.2 / 2.88
HALF_FIELD = 58.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.857, 2.7, (1.883, 40.8)),  # 1
    (24.161, 4.85, None),
    (29.02, 2.5, (1.883, 40.8)),
    (19.322, 2.97, None),
    (22.072, 2.5, (1.8061, 40.88)),  # 5
    (12.388, 12.51, None),
    (-50.251, 1.7, (1.437, 95.1)),
    (33.573, 0.42, None),
    (30.981, 4.0, (1.90366, 31.32)),
    (90.155, 28.04, None),  # 10
    (16.598, 4.0, (1.8061, 40.88)),
    (22.336, 7.98, None),
    (INF, 1.25, None),  # 13: stop
    (41.481, 0.7, (1.51633, 64.14)),
    (31.481, 2.58, (1.497, 81.61)),  # 15
    (-27.003, 2.61, None),
    (-14.574, 0.8, (1.53996, 59.46)),
    (12.504, 3.11, (1.497, 81.61)),
    (1684.817, 0.15, None),
    (26.235, 3.41, (1.497, 81.61)),  # 20
    (-23.92, 0.15, None),
    (-171.223, 3.0, (1.437, 95.1)),
    (-17.233, 1.0, None),
    (33.531, 2.09, (1.56883, 56.36)),
    (-172.91, 0.8, (1.90366, 31.32)),  # 25
    (16.111, 1.81, None),
    (21.0, 4.0, (1.51633, 64.06)),
    (-119.058, 14.59, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 5.07542e-05, -3.26124e-07, 7.23527e-10, -5.64831e-13, 0.0),
    6: (-0.545, 5.47849e-05, -3.95024e-07, -1.11242e-09, 1.043e-11, -2.1235e-14),
    11: (0.0, 2.79972e-05, 1.18399e-07, 2.94567e-09, -8.36669e-12, 0.0),
    12: (0.0, 6.23392e-05, 3.91477e-07, 4.86816e-09, -1.84851e-11, 0.0),
    20: (0.0, -3.06299e-05, 2.92993e-07, -2.5356e-09, 3.6819e-11, 0.0),
    21: (0.0, 4.70106e-05, 1.86947e-07, -1.29414e-09, 3.34999e-11, 0.0),
    27: (0.0, 5.0845e-06, -9.63084e-08, 4.37614e-10, 0.0, 0.0),
    28: (0.0, 2.32475e-05, -2.19104e-07, 1.79764e-09, -1.41583e-11, 5.5114e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958656B2/example-12")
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
