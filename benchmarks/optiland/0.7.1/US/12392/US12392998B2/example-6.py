"""US12392998B2/example-6: wide-angle lens, 4 elements, 0.22 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.22 / 2.79
HALF_FIELD = 59.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, (1.5168, 64.2)),  # 1
    (INF, 0.025, (1.5229, 50.3)),
    (0.0953, 0.116, None),
    (0.1641, 0.089, (1.59, 31)),
    (INF, 0.102, (1.5168, 64.2)),  # 5
    (INF, 0.102, (1.5168, 64.2)),
    (INF, 0.03, (1.633, 23.3)),  # 7: stop
    (0.0901, 0.11, (1.69, 35)),
    (-0.3208, 0.048, None),
    (INF, 0.1, (1.5168, 64.2)),  # 10
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.5123, 1.50191e+02, -5.41471e+03, 8.59473e+04, 2.08109e+06, -6.15035e+07),
    4: (-2.57106, 3.13721e+01, 5.22013e+02, -1.34901e+05, 7.80377e+06, -1.52685e+08),
    8: (-0.318691, -1.97315e+02, -1.82279e+03, -1.67855e+06, 2.82214e+08, -2.05717e+10),
    9: (5.11486, 5.54827e+01, -2.90091e+03, 5.31654e+05, -3.70522e+07, 1.24796e+09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12392998B2/example-6")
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
