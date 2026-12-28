"""US10082648B2/table-1: wide-angle lens, 5 elements, 6.26 mm, f/1.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.26 / 1.66
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.968, 4.936, (1.58313, 59.5)),  # 1
    (2.206, 4.352, None),
    (16.598, 3.9, (1.83481, 42.7)),
    (-19.444, 0.788, None),
    (INF, 2.834, None),  # 5: stop
    (8.751, 1.0, (1.94595, 18)),
    (5.386, 3.8, (1.55032, 75.5)),
    (-12.923, 0.889, None),
    (6.749, 2.5, (1.55332, 71.7)),
    (14.838, 3.055, None),  # 10
    (INF, 1.9, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -5.92209e-04, -3.49682e-05, 8.18439e-07, -5.71683e-09),
    2: (-1.0, -1.83724e-03, -2.7705e-04, 2.2294e-05, -5.45134e-07),
    9: (0.0, 3.35987e-05, 2.07529e-05, -1.4926e-06, 5.03668e-08),
    10: (0.0, 6.61187e-04, 2.50849e-05, -2.67851e-06, 9.50132e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10082648B2/table-1")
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
