"""US8896941B2/table-1: camera lens, 8 elements, 36.01 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 36.01 / 1.85
HALF_FIELD = 21.885

ROWS = [  # radius, thickness, (index, Abbe number)
    (132.7002, 1.4, (1.58913, 61.18)),  # 1
    (25.8526, 9.59, None),
    (29.7335, 5.09, (1.7725, 49.61)),
    (-801.6732, 0.1, None),
    (20.3542, 4.65, (1.834, 37.17)),  # 5
    (15.3218, 5.97, None),
    (INF, 11.2452, None),  # 7: stop
    (-15.0395, 1.5, (1.84666, 23.78)),
    (-662.9579, 4.5, (1.804, 46.58)),
    (-27.5128, 0.69, None),  # 10
    (-100.0, 0.05, (1.55389, 38.09)),
    (-100.0, 4.39, (1.804, 46.58)),
    (-29.228, 0.1, None),
    (-289.2477, 3.73, (1.804, 46.58)),
    (-38.0644, 37.0, None),  # 15
    (INF, 1.5, (1.51633, 64.15)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -8.7071e-06, 5.0224e-09, -4.5994e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8896941B2/table-1")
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
