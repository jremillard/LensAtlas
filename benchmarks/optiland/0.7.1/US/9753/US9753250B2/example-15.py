"""US9753250B2/example-15: camera lens, 11 elements, 24.5 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 24.5 / 1.45
HALF_FIELD = 44.455

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.321, 2.0, (1.48749, 70.23)),  # 1
    (29.302, 10.64, None),
    (49.251, 1.5, (1.497, 81.54)),
    (25.239, 15.65, None),
    (-241.536, 1.5, (1.51633, 64.14)),  # 5
    (50.935, 4.33, None),
    (46.046, 7.7, (2.00069, 25.46)),
    (-1985.913, 0.2, None),
    (27.46, 1.5, (1.56732, 42.82)),
    (21.349, 14.55, None),  # 10
    (-81.546, 1.5, (1.85478, 24.8)),
    (27.67, 10.8, (1.72916, 54.68)),
    (-77.224, 0.2, None),
    (42.618, 9.1, (1.72903, 54.04)),
    (-46.941, 1.0, None),  # 15
    (INF, 4.0, None),  # 16: stop
    (167.416, 1.5, (1.58313, 59.38)),
    (27.078, 13.67, None),
    (45.268, 8.02, (1.72916, 54.68)),
    (-34.847, 0.69, None),  # 20
    (427.683, 1.5, (1.59551, 39.24)),
    (28.13, 22.95, None),
    (INF, 2.5, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -4.49684e-06, -2.7948e-09, 3.4298e-12),
    15: (0.0, 2.09734e-06, -3.08647e-09, 0.0),
    17: (0.0, 6.93315e-06, -3.11419e-08, 0.0),
    18: (0.0, 1.03662e-05, -2.15117e-08, -5.95705e-11),
    19: (0.0, -4.95881e-06, 7.19135e-09, -1.10419e-11),
    20: (0.0, 7.61929e-06, -2.45117e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-15")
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
