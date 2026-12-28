"""US10254509B2/example-5: camera lens, 13 elements, 24.49 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 24.49 / 1.43
HALF_FIELD = 24.055

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.02, 1.0, (1.48749, 70.23)),  # 1
    (16.482, 3.18, None),
    (26.739, 7.0, (1.9027, 31)),
    (-35.394, 1.0, (1.64769, 33.79)),
    (14.054, 11.4, None),  # 5
    (-13.956, 1.0, (1.85025, 30.05)),
    (-22.238, 0.2, None),
    (-45.704, 5.87, (1.58313, 59.38)),
    (-17.089, 1.0, None),
    (INF, 1.0, None),  # 10: stop
    (30.788, 9.04, (1.59522, 67.74)),
    (-22.492, 1.0, (1.85025, 30.05)),
    (-32.851, 0.2, None),
    (330.238, 1.0, (1.53071, 55.69)),
    (23.483, 5.15, None),  # 15
    (22.646, 4.76, (1.53071, 55.69)),
    (-535.37, 1.45, None),
    (114.859, 3.0, (1.7432, 49.34)),
    (-166.459, 0.2, None),
    (31.695, 1.0, (1.68893, 31.07)),  # 20
    (14.971, 3.51, None),
    (78.208, 2.32, (1.804, 46.57)),
    (-79.338, 2.7, None),
    (-21.784, 1.0, (1.68893, 31.07)),
    (-31.308, 13.5, None),  # 25
    (INF, 2.0, (1.51633, 64.14)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.57574e-06, -7.57764e-09, 7.98133e-12),
    8: (0.0, 7.40922e-06, 4.73722e-09, 0.0),
    9: (0.0, 1.58406e-06, 2.70273e-08, 2.01202e-11),
    14: (0.0, -9.59358e-06, -2.37979e-08, 0.0),
    15: (0.0, 1.7279e-05, -4.76454e-08, 5.31156e-11),
    16: (0.0, -1.02055e-06, -3.06189e-08, 0.0),
    17: (0.0, -1.43982e-05, 2.14247e-08, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10254509B2/example-5")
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
