"""US10191253B2/example-10: camera lens, 12 elements, 20.62 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 20.62 / 1.29
HALF_FIELD = 31.165

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.139, 1.5, (1.48749, 70.23)),  # 1
    (19.428, 2.14, None),
    (25.204, 3.0, (2.001, 29.14)),
    (30.0, 0.89, None),
    (32.668, 3.89, (2.001, 29.14)),  # 5
    (145.374, 1.06, (1.69895, 30.13)),
    (15.005, 7.16, None),
    (-16.973, 1.2, (1.85478, 24.8)),
    (33.157, 6.55, (1.8044, 39.59)),
    (-31.101, 0.4, None),  # 10
    (-291.093, 4.14, (2.001, 29.14)),
    (-33.778, 0.55, None),
    (31.502, 4.59, (1.72916, 54.68)),
    (-2185.944, 1.4, None),
    (INF, 4.14, None),  # 15: stop
    (228.186, 1.2, (1.58313, 59.38)),
    (18.79, 9.36, None),
    (30.585, 7.76, (1.6935, 53.21)),
    (-27.119, 2.2, None),
    (-47.315, 1.5, (1.85478, 24.8)),  # 20
    (25.46, 5.95, (1.72916, 54.68)),
    (-38.878, 13.73, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -3.19803e-05, 2.26858e-07, -5.60129e-10),
    17: (0.0, -3.67839e-05, 2.04164e-07, -5.35483e-10),
    18: (0.0, -5.17599e-06, -6.11069e-09, -2.12624e-11),
    19: (0.0, 1.87622e-05, -1.76699e-08, -1.41729e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191253B2/example-10")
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
