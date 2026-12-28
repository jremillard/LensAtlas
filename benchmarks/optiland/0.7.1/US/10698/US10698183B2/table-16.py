"""US10698183B2/table-16: wide-angle lens, 7 elements, 5.218 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.218 / 1.46
HALF_FIELD = 60.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.891, 2.028, (1.80139, 45.5)),  # 1
    (3.308, 2.593, None),
    (-6.264, 2.731, (1.95375, 32.3)),
    (-8.835, -0.325, None),
    (INF, 1.761, None),  # 5: stop
    (33.601, 4.741, (1.91082, 35.3)),
    (-20.878, 1.988, None),
    (INF, 0.335, None),
    (9.588, 4.003, (1.4971, 81.6)),
    (-13.99, 0.105, None),  # 10
    (262.809, 0.632, (1.84666, 23.8)),
    (7.735, 3.674, (1.4971, 81.6)),
    (-14.486, -0.5, None),
    (INF, 2.22, None),
    (9.173, 2.519, (1.58313, 59.5)),  # 15
    (13.045, 3.813, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0805, -2.17353e-03, 8.6624e-06, 2.08794e-06, -8.0841e-08, 1.01806e-09),
    2: (-0.8692, -2.44249e-03, -1.25315e-05, 2.02207e-05, -1.61188e-06, 6.86824e-08),
    9: (0.0, -5.81662e-05, -8.54969e-06, 1.38246e-06, -6.21286e-08, 1.20294e-09),
    10: (0.0, 4.27312e-04, -3.19596e-06, 1.00664e-06, -4.35215e-08, 9.66803e-10),
    15: (0.0, -4.99928e-04, -1.83522e-06, 1.49723e-07, -7.0203e-09, 1.28914e-10),
    16: (0.0, -1.33728e-03, 1.02292e-05, -5.11577e-07, 2.26827e-08, -3.03228e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698183B2/table-16")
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
