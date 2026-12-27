"""US9753250B2/example-2: camera lens, 10 elements, 24 mm, f/2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 24 / 2.09
HALF_FIELD = 44.195

ROWS = [  # radius, thickness, (index, Abbe number)
    (126.45, 1.5, (1.48749, 70.23)),  # 1
    (14.179, 12.47, None),
    (-56.924, 2.35, (1.65412, 39.68)),
    (-30.474, 3.09, None),
    (-28.811, 1.5, (1.58313, 59.38)),  # 5
    (-52.699, 2.77, None),
    (-132.376, 1.5, (1.76182, 26.52)),
    (54.092, 3.88, (1.741, 52.64)),
    (-42.651, 0.15, None),
    (143.73, 4.7, (1.59282, 68.63)),  # 10
    (-23.577, 1.0, None),
    (INF, 4.38, None),  # 12: stop
    (60.629, 1.2, (1.58313, 59.38)),
    (23.225, 7.79, None),
    (52.626, 5.67, (1.59282, 68.63)),  # 15
    (-26.806, 1.31, None),
    (306.521, 2.51, (1.8061, 40.92)),
    (-48.526, 1.5, (1.68893, 31.07)),
    (26.673, 20.23, None),
    (INF, 2.5, (1.51633, 64.14)),  # 20
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -2.86415e-05, 4.34724e-07, -1.59795e-09),
    6: (0.0, 1e-05, 4.51856e-07, -1.41922e-09),
    13: (0.0, 7.5582e-06, -8.73422e-08, 0.0),
    14: (0.0, 1.32833e-05, -7.83359e-08, 0.0),
    17: (0.0, -1.74249e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-2")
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
