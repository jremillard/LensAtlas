"""US8970968B2/table-1: camera lens, 8 elements, 8.5 mm, f/1.9. Optiland 0.7.1.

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
HALF_FIELD = 30.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1072.616, 0.8, (1.5168, 64.2)),  # 1
    (5.896, 2.461, None),
    (-19.039, 0.8, (1.59551, 39.2)),
    (7.534, 3.646, (1.883, 40.8)),
    (-20.795, 0.1, None),  # 5
    (9.939, 2.278, (1.7725, 49.6)),
    (-19.654, 0.8, (1.58144, 40.9)),
    (16.145, 2.572, None),
    (INF, 2.205, None),  # 9: stop
    (-6.986, 1.0, (1.76182, 26.6)),  # 10
    (7.766, 2.792, (1.75501, 51.2)),
    (-11.214, 1.232, None),
    (14.507, 2.818, (1.8061, 40.7)),
    (-21.008, 4.194, None),
    (INF, 0.55, (1.5168, 64.2)),  # 15
    (INF, 2.02, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.529877, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 5.422e-05, 9.393e-06, 1.579e-08),
    13: (0.0, -2.804e-04, 1.077e-06, 5.386e-08),
    14: (0.0, -1.145e-04, -3.647e-06, 1.262e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8970968B2/table-1")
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
