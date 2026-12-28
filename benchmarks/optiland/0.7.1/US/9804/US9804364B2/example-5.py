"""US9804364B2/example-5: miniature camera lens, 6 elements, 6.781 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.781 / 2.46
HALF_FIELD = 41.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-248.941, 1.481, (1.5438, 55.57)),  # 1
    (-23.657, 0.37, None),
    (INF, 0.055, None),  # 3: stop
    (7.471, 1.113, (1.5438, 55.57)),
    (-4.713, 0.04, None),  # 5
    (6.329, 0.606, (1.6142, 25.58)),
    (3.0, 1.12, None),
    (-8.108, 0.7, (1.6142, 25.58)),
    (17.701, 0.195, None),
    (-35.0, 1.772, (1.5346, 56.16)),  # 10
    (-1.915, 0.902, None),
    (32.003, 0.95, (1.5346, 56.16)),
    (2.3, 1.3, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.335, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -3.392e-03, 3.309e-05, 7.116e-06, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 1.717e-03, -4.359e-04, 1.704e-04, 0.0, 0.0, 0.0, 0.0),
    4: (1.011, 7.227e-03, -1.705e-03, 4.264e-04, -1.233e-04, 0.0, 0.0, 0.0),
    5: (3.907, 1.836e-02, -7.84e-03, 1.822e-03, -1.749e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.569e-02, -5.368e-04, -1.383e-03, 4.016e-04, -3.957e-05, 0.0, 0.0),
    7: (-4.98, -9.296e-03, 4.46e-03, -2.35e-03, 4.838e-04, -4.444e-05, 0.0, 0.0),
    8: (0.0, -2.432e-02, -9.833e-05, 1.089e-03, -1.292e-04, -1.395e-06, 0.0, 0.0),
    9: (0.0, -1.763e-02, 2.12e-04, 9.477e-06, -1.3e-05, 3.858e-06, 0.0, 0.0),
    10: (0.0, 9.31e-04, -7.926e-04, -1.93e-04, 6.489e-05, -4.362e-06, 0.0, 0.0),
    11: (-2.93, -1.661e-02, 3.287e-03, -5.536e-04, 8.704e-05, -5.056e-06, -8.9e-08, 1.121e-08),
    12: (0.0, -1.048e-02, 7.338e-04, -1.602e-05, 1.182e-07, -3.665e-08, 2.222e-09, -3.549e-11),
    13: (-5.11, -9.167e-03, 9.661e-04, -7.557e-05, 3.561e-06, -9.042e-08, 9.343e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9804364B2/example-5")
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
