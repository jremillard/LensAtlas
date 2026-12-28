"""US8970968B2/table-10: camera lens, 8 elements, 8.5 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 8.5 / 1.9
HALF_FIELD = 30.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-185.626, 0.8, (1.8042, 46.5)),  # 1
    (7.056, 1.87, None),
    (-23.96, 0.8, (1.59551, 39.2)),
    (7.808, 3.422, (1.883, 40.8)),
    (-15.577, 0.1, None),  # 5
    (8.846, 2.653, (1.7725, 49.6)),
    (-48.559, 0.8, (1.58144, 40.9)),
    (12.233, 2.145, None),
    (INF, 2.435, None),  # 9: stop
    (-6.621, 1.0, (1.76182, 26.6)),  # 10
    (11.577, 2.3, (1.75501, 51.2)),
    (-9.976, 1.232, None),
    (15.612, 2.322, (1.72903, 54)),
    (-16.856, 6.335, None),
    (INF, 0.55, (1.5168, 64.2)),  # 15
    (INF, 0.62, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.530312, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 5.306e-05, 1.225e-05, -2.065e-08),
    13: (0.0, -3.359e-04, 2.201e-06, 5.267e-08),
    14: (0.0, -1.177e-04, -4.555e-06, 1.583e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8970968B2/table-10")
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
