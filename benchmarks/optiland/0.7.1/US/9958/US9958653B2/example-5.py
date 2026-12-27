"""US9958653B2/example-5: camera lens, 13 elements, 14.43 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 14.43 / 1.25
HALF_FIELD = 41.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.0, 1.5, (1.51633, 64.14)),  # 1
    (18.17, 4.0, None),
    (28.573, 1.5, (1.43875, 94.93)),
    (15.059, 5.57, None),
    (39.782, 1.5, (1.497, 81.61)),  # 5
    (21.771, 6.21, (2.001, 29.13)),
    (-163.886, 1.0, (1.51633, 64.14)),
    (15.085, 7.58, None),
    (-20.995, 1.2, (1.84666, 23.78)),
    (20.978, 6.12, (1.72916, 54.68)),  # 10
    (-34.822, 1.4, None),
    (INF, 1.0, None),  # 12: stop
    (83.738, 6.07, (1.90366, 31.32)),
    (-27.721, 0.4, None),
    (22.24, 8.81, (1.43875, 94.93)),  # 15
    (-22.947, 1.2, (2.001, 29.13)),
    (-60.576, 2.1, None),
    (108.64, 1.2, (1.7432, 49.34)),
    (22.708, 6.73, None),
    (45.35, 6.49, (1.72903, 54.04)),  # 20
    (-18.174, 0.4, None),
    (-32.398, 1.5, (1.80518, 25.42)),
    (-99.166, 11.33, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -6.23121e-06, 1.18132e-08, -1.23403e-10),
    18: (0.0, 4.49362e-05, -2.7014e-07, 3.65234e-10),
    19: (0.0, 6.80175e-05, -1.65974e-07, -4.13549e-10),
    20: (0.0, -8.97352e-07, 7.39063e-08, -2.52588e-10),
    21: (0.0, 3.80931e-05, -7.73568e-09, 1.2869e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-5")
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
