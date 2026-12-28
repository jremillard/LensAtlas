"""US10254509B2/example-1: camera lens, 15 elements, 24.5 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 24.5 / 1.47
HALF_FIELD = 41.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (59.575, 2.0, (1.48749, 70.23)),  # 1
    (23.379, 10.29, None),
    (69.124, 2.0, (1.437, 95.1)),
    (23.655, 6.3, None),
    (132.142, 5.16, (1.92119, 23.96)),  # 5
    (-67.47, 1.5, (1.59282, 68.63)),
    (135.429, 11.89, None),
    (-49.057, 1.5, (1.85478, 24.8)),
    (98.906, 0.2, None),
    (44.692, 4.73, (1.72903, 54.04)),  # 10
    (-290.424, 0.4, None),
    (441.015, 6.77, (1.883, 40.8)),
    (-37.94, 6.86, None),
    (INF, 1.5, None),  # 14: stop
    (-434.533, 7.58, (1.497, 81.61)),  # 15
    (-20.345, 1.5, (1.85478, 24.8)),
    (142.167, 3.4, None),
    (-58.386, 5.87, (1.94595, 17.98)),
    (-31.925, 3.56, None),
    (34.146, 12.39, (1.53071, 55.69)),  # 20
    (-42.385, 2.0, None),
    (-97.356, 3.03, (1.437, 95.1)),
    (-42.327, 0.2, None),
    (39.142, 1.5, (1.85478, 24.8)),
    (23.246, 10.54, None),  # 25
    (-40.795, 1.5, (1.63493, 23.9)),
    (-334.124, 0.2, None),
    (49.762, 4.16, (1.92119, 23.96)),
    (154.193, 12.96, None),
    (INF, 2.5, (1.51633, 64.14)),  # 30
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -1.06007e-05, -5.13684e-09, -1.40909e-11),
    10: (0.0, -1.09299e-05, 6.94094e-09, -1.57038e-12),
    20: (0.0, -6.38321e-06, -1.98388e-09, -8.24194e-13),
    21: (0.0, 2.52998e-06, -7.21128e-09, 6.65254e-12),
    22: (0.0, 2.43954e-06, 3.15606e-09, -3.12737e-11),
    23: (0.0, 4.36025e-06, 1.26937e-08, -3.6655e-11),
    26: (0.0, -1.35451e-05, -4.65037e-09, -3.5202e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10254509B2/example-1")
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
