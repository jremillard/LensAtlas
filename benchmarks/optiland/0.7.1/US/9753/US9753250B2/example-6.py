"""US9753250B2/example-6: camera lens, 13 elements, 12.34 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 12.34 / 2
HALF_FIELD = 44.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.269, 0.8, (1.51633, 64.14)),  # 1
    (9.0, 2.88, None),
    (14.875, 0.98, (1.60738, 56.81)),
    (8.602, 6.46, None),
    (-12590.205, 2.32, (1.90366, 31.32)),  # 5
    (-27.922, 1.27, None),
    (-25.069, 0.51, (1.85026, 32.27)),
    (19.618, 0.0, (1.56384, 60.67)),
    (19.618, 2.96, (1.67003, 47.23)),
    (-42.674, 0.36, None),  # 10
    (21.47, 4.49, (1.58313, 59.38)),
    (-12.776, 1.0, None),
    (INF, 2.5, None),  # 13: stop
    (-49.968, 0.4, (1.51633, 64.14)),
    (14.018, 3.41, None),  # 15
    (15.136, 4.1, (1.59522, 67.74)),
    (-25.857, 1.02, None),
    (1031.459, 2.16, (1.883, 40.76)),
    (-20.413, 0.0, (1.56384, 60.67)),
    (-20.413, 0.5, (1.80518, 25.42)),  # 20
    (25.428, 1.24, None),
    (179.815, 1.48, (1.8061, 40.92)),
    (-81.78, 8.99, None),
    (INF, 0.65, (1.51633, 64.14)),
    (INF, 0.85, None),  # 25
    (INF, 1.9, (1.5231, 54.49)),
    (INF, 0.76, (1.513, 64.12)),
    (INF, 0.45, None),
    (INF, 0.8, (1.507, 63.37)),
    (INF, 0.75, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -5.51305e-05, -2.14822e-07, 0.0),
    12: (0.0, 4.41151e-05, 0.0, 0.0),
    22: (0.0, -7.18975e-05, 1.13351e-06, -1.62817e-08),
    23: (0.0, 4.15279e-05, 1.19588e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-6")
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
