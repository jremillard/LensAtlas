"""US10095009B2/example-2: camera lens, 14 elements, 56.68 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 56.68 / 3.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (91.9997, 4.3, (1.58913, 61.14)),  # 1
    (32728.3506, 0.1, None),
    (103.5029, 1.71, (1.57501, 41.5)),
    (37.1562, 7.1, (1.497, 81.54)),
    (800.698, 13.943, None),  # 5
    (-138.7104, 0.84, (1.883, 40.76)),
    (50.2907, 2.082, None),
    (-39.0158, 0.85, (1.72916, 54.68)),
    (41.0606, 2.3, (1.92286, 20.88)),
    (699.9873, 16.147, None),  # 10
    (INF, 1.0, None),  # 11: stop
    (31.9576, 3.2, (1.72777, 40.33)),
    (165.8017, 6.466, None),
    (46.3121, 5.75, (1.43387, 95.2)),
    (-25.9999, 0.3, None),  # 15
    (36.9852, 1.0, (1.84666, 23.78)),
    (18.6214, 6.416, None),
    (27.9645, 3.91, (1.757, 47.82)),
    (-39.7835, 0.85, (1.801, 34.97)),
    (98.376, 14.41, None),  # 20
    (2313.4207, 2.473, (1.92286, 18.9)),
    (-69.8033, 1.0, (1.72916, 54.68)),
    (27.5001, 7.289, None),
    (INF, 4.0, (1.48749, 70.23)),
    (-56.2921, 18.919, None),  # 25
    (INF, 0.59, (1.54763, 54.98)),
    (INF, 0.81, None),
    (INF, 1.45, (1.54763, 54.98)),
    (INF, 0.5, None),
    (INF, 0.7, (1.49784, 54.98)),  # 30
    (INF, 1.119, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    12: (0.0, -1.3337754e-05, 4.4407315e-06, -3.8106054e-06, 4.3233926e-07, -1.7323699e-08, -1.1735316e-09, 9.8451835e-11, -5.5841669e-12),
    13: (0.0, -3.3469314e-06, 1.4768925e-05, -3.0380374e-07, -2.703758e-07, 4.4505911e-08, -3.7651521e-10, -3.4772994e-10, 1.4037679e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10095009B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
