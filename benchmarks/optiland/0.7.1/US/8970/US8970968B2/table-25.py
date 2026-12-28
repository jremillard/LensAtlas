"""US8970968B2/table-25: camera lens, 8 elements, 8.5 mm, f/1.9. Optiland 0.7.1.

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
HALF_FIELD = 30.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.928, 0.8, (1.6968, 55.5)),  # 1
    (6.395, 3.089, None),
    (-18.134, 0.8, (1.59551, 39.2)),
    (10.028, 5.0, (1.883, 40.8)),
    (-24.786, 0.1, None),  # 5
    (8.659, 3.378, (1.7725, 49.6)),
    (-14.254, 0.8, (1.59551, 39.2)),
    (130.121, 1.24, None),
    (INF, 1.808, None),  # 9: stop
    (-8.493, 0.8, (1.76182, 26.6)),  # 10
    (5.628, 3.439, (1.75501, 51.2)),
    (-40.577, 1.297, None),
    (14.756, 2.17, (1.8061, 40.7)),
    (-23.985, 5.088, None),
    (INF, 0.55, (1.5168, 64.2)),  # 15
    (INF, 0.62, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.530705, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 3.135e-04, 2.607e-05, -2.321e-07),
    13: (0.0, -3.426e-04, 6.564e-06, 6.307e-08),
    14: (0.0, -1.363e-04, -4.885e-06, 2.545e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8970968B2/table-25")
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
