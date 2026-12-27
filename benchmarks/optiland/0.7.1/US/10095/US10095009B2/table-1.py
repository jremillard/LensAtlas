"""US10095009B2/table-1: camera lens, 14 elements, 56.68 mm, f/3.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 56.68 / 3.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (93.4577, 4.3, (1.58913, 61.14)),  # 1
    (INF, 0.1, None),
    (103.1337, 1.71, (1.58144, 40.75)),
    (37.952, 7.15, (1.497, 81.54)),
    (1295.9911, 14.332, None),  # 5
    (-114.4807, 0.84, (1.883, 40.76)),
    (54.623, 1.998, None),
    (-39.704, 0.85, (1.72916, 54.68)),
    (39.704, 2.2, (1.92286, 20.88)),
    (503.7335, 15.857, None),  # 10
    (INF, 1.0, None),  # 11: stop
    (35.2473, 3.2, (1.72777, 40.33)),
    (302.5188, 6.51, None),
    (68.0514, 5.7, (1.43875, 94.93)),
    (-23.0494, 0.3, None),  # 15
    (40.9271, 1.0, (1.84666, 23.78)),
    (20.289, 6.488, None),
    (28.8457, 3.86, (1.7432, 49.34)),
    (-43.307, 0.85, (1.801, 34.97)),
    (107.9227, 15.478, None),  # 20
    (INF, 2.61, (1.92286, 18.9)),
    (-68.185, 1.1, (1.72916, 54.68)),
    (27.9438, 6.213, None),
    (INF, 3.58, (1.48749, 70.23)),
    (-55.5622, 19.027, None),  # 25
    (INF, 0.6, (1.54763, 54.98)),
    (INF, 0.81, None),
    (INF, 1.55, (1.54763, 54.98)),
    (INF, 0.5, None),
    (INF, 0.7, (1.49784, 54.98)),  # 30
    (INF, 1.12, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    12: (0.0, -1.214998e-05, 4.7067069e-06, -3.4603603e-06, 4.1742359e-07, -1.8773629e-08, -1.2486166e-09, 9.5621054e-11, -5.6719225e-12),
    13: (0.0, 8.2860572e-07, 1.5620405e-05, 4.0098895e-07, -3.0524648e-07, 4.2803201e-08, -4.0112483e-10, -3.4720627e-10, 1.4077889e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10095009B2/table-1")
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
