"""US8970968B2/table-7: camera lens, 8 elements, 8.5 mm, f/1.9. Optiland 0.7.1.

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
HALF_FIELD = 30.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.8, (1.6968, 55.5)),  # 1
    (6.285, 2.275, None),
    (-17.783, 0.8, (1.59551, 39.2)),
    (8.13, 4.102, (1.883, 40.8)),
    (-21.07, 0.1, None),  # 5
    (8.733, 3.089, (1.7725, 49.6)),
    (-16.024, 0.8, (1.59551, 39.2)),
    (52.481, 1.485, None),
    (INF, 1.811, None),  # 9: stop
    (-8.207, 0.88, (1.76182, 26.6)),  # 10
    (6.072, 3.115, (1.75501, 51.2)),
    (-19.702, 1.385, None),
    (15.955, 2.895, (1.8061, 40.7)),
    (-22.945, 3.601, None),
    (INF, 0.55, (1.5168, 64.2)),  # 15
    (INF, 2.02, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.531066, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 2.862e-04, 2.036e-05, -1.228e-07),
    13: (0.0, -2.531e-04, 6.753e-06, 4.319e-08),
    14: (0.0, -1.068e-04, -1.795e-06, 2.02e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8970968B2/table-7")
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
