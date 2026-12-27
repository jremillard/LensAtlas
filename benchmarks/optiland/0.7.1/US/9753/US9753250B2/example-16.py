"""US9753250B2/example-16: camera lens, 12 elements, 24.5 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 24.5 / 1.45
HALF_FIELD = 44.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.863, 2.0, (1.48749, 70.23)),  # 1
    (27.935, 9.26, None),
    (42.259, 1.5, (1.497, 81.54)),
    (22.174, 15.55, None),
    (-426.758, 1.5, (1.51633, 64.14)),  # 5
    (41.883, 6.68, (2.00069, 25.46)),
    (1318.081, 0.2, None),
    (29.655, 1.5, (1.60562, 43.7)),
    (21.775, 9.9, None),
    (-88.475, 1.5, (1.85478, 24.8)),  # 10
    (29.561, 10.35, (1.72916, 54.68)),
    (-73.426, 1.67, None),
    (49.889, 9.59, (1.72903, 54.04)),
    (-39.569, 1.0, None),
    (INF, 4.0, None),  # 15: stop
    (239.542, 1.5, (1.58313, 59.38)),
    (29.798, 15.27, None),
    (48.91, 8.34, (1.72916, 54.68)),
    (-32.801, 0.2, None),
    (-1003.642, 4.99, (1.72916, 54.68)),  # 20
    (-39.24, 1.5, (1.6398, 34.46)),
    (31.117, 19.5, None),
    (INF, 2.5, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -5.28496e-06, -4.77651e-09, 6.32884e-12),
    14: (0.0, 4.57769e-07, -3.11361e-09, -3.02206e-13),
    16: (0.0, 8.8065e-06, -3.52603e-08, 0.0),
    17: (0.0, 1.2347e-05, -2.56948e-08, -5.18706e-11),
    18: (0.0, -5.97175e-06, 1.94629e-09, 3.92263e-12),
    19: (0.0, 8.71036e-06, -8.34299e-09, 1.51616e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-16")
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
