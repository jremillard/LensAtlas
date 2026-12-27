"""US10073255B2/example-4: camera lens, 15 elements, 16.67 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 16.67 / 1.24
HALF_FIELD = 33.775

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.06, 2.48, (1.48749, 70.23)),  # 1
    (15.89, 6.27, None),
    (36.526, 2.5, (1.497, 81.61)),
    (14.421, 4.13, None),
    (40.489, 5.59, (2.001, 29.13)),  # 5
    (-40.489, 1.3, (1.60342, 38.03)),
    (21.327, 5.94, None),
    (-18.152, 1.5, (1.673, 38.15)),
    (51.277, 4.81, (1.59282, 68.63)),
    (-51.277, 0.24, None),  # 10
    (-86.319, 4.02, (1.762, 40.1)),
    (-27.68, 1.0, None),
    (INF, 1.5, None),  # 13: stop
    (48.618, 7.37, (1.59282, 68.63)),
    (-48.618, 0.2, None),  # 15
    (76.695, 1.59, (1.84666, 23.78)),
    (45.653, 5.54, (1.437, 95.1)),
    (-94.33, 0.2, None),
    (81.029, 2.49, (1.7432, 49.34)),
    (38.257, 2.66, None),  # 20
    (51.308, 8.63, (1.497, 81.61)),
    (-26.655, 1.98, None),
    (247.923, 2.14, (1.85025, 30.05)),
    (-99.447, 1.0, (1.6668, 33.05)),
    (19.8, 7.57, None),  # 25
    (29.883, 5.18, (1.59282, 68.63)),
    (-53.477, 11.0, None),
    (INF, 4.11, (1.51633, 64.14)),
    (INF, 2.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 6.39453e-06, -5.82819e-08, 1.46593e-10),
    4: (-0.828, 2.81137e-05, -6.66953e-08, 2.46322e-13),
    19: (0.0, -3.96187e-07, 1.84354e-08, -1.16042e-10),
    20: (0.0, 1.87054e-05, 8.61743e-08, -4.73479e-11),
    21: (0.0, 1.05728e-05, 7.4274e-08, -4.38814e-11),
    22: (0.0, 1.35526e-05, -2.20924e-08, -2.06785e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10073255B2/example-4")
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
