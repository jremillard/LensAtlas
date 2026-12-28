"""US8390943B2/example-6: camera lens, 8 elements, 18.35 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 18.35 / 2.89
HALF_FIELD = 33.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.46, 0.95, (1.53071, 55.67)),  # 1
    (8.762, 1.4, None),
    (27.091, 2.48, (1.834, 37.16)),
    (-27.931, 0.68, (1.48749, 70.23)),
    (100.8, 1.82, None),  # 5
    (INF, 4.42, None),  # 6: stop
    (-13.489, 0.82, (1.84, 24)),
    (162.565, 0.59, None),
    (-250.212, 5.13, (1.741, 52.64)),
    (-10.79, 0.51, None),  # 10
    (31.744, 4.62, (1.7432, 49.34)),
    (-37.928, 1.4, None),
    (-238.328, 1.0, (1.51633, 64.14)),
    (-55.574, 1.68, (1.76182, 26.52)),
    (68.111, 13.38, None),  # 15
    (INF, 4.05, (1.51633, 64.14)),
    (INF, 2.07, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (1.159, 4.56502e-05, -1.39874e-09, 2.74264e-11),
    2: (0.273, 3.93049e-05, 1.98347e-10, -2.83272e-10),
    11: (-0.01, -2.82264e-05, 9.40616e-10, 2.10448e-09),
    12: (0.382, -7.58543e-06, -1.43213e-07, 3.02164e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8390943B2/example-6")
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
