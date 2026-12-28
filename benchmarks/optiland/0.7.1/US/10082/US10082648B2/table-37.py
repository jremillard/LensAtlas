"""US10082648B2/table-37: wide-angle lens, 6 elements, 6.27 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.27 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.563, 2.893, (1.58913, 61.3)),  # 1
    (2.756, 3.376, None),
    (-6.672, 2.247, (1.85135, 40.1)),
    (-6.399, -0.434, None),
    (INF, 3.102, None),  # 5: stop
    (62.161, 3.123, (1.59282, 68.6)),
    (-8.555, 0.1, None),
    (12.136, 3.189, (1.83481, 42.7)),
    (-15.408, 0.8, (1.94595, 18)),
    (20.604, 0.409, None),  # 10
    (14.263, 4.115, (1.55332, 71.7)),
    (-135.674, 3.055, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A14
    1: (-1.0, -2.89349e-04, -8.99891e-04, 0.0, -5.60232e-05, 0.0, 4.18669e-07, 0.0, 1.19427e-07, 0.0, -4.20148e-09, 0.0, 4.38636e-11),
    2: (-1.0, 0.0, -2.00874e-03, 0.0, -8.11287e-05, 0.0, -3.54775e-05, 0.0, 9.91674e-06, 0.0, -8.21335e-07, 0.0, 2.5729e-08),
    3: (-1.0, 0.0, -2.28195e-03, 0.0, 7.94055e-05, 0.0, -3.97875e-05, 0.0, 7.22797e-06, 0.0, -4.44e-07, 0.0, 0.0),
    4: (-1.0, 0.0, -9.54252e-04, 0.0, 2.96517e-05, 0.0, -6.27985e-06, 0.0, 7.83979e-07, 0.0, -3.51431e-08, 0.0, 0.0),
    11: (0.0, 0.0, -2.53188e-04, 0.0, 2.31737e-05, 0.0, -1.48152e-06, 0.0, 4.24313e-08, 0.0, -3.95478e-10, 0.0, 0.0),
    12: (0.0, 0.0, -1.62301e-03, 0.0, 1.05056e-04, 0.0, -2.80912e-06, 0.0, -1.56731e-08, 0.0, 1.82684e-09, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10082648B2/table-37")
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
