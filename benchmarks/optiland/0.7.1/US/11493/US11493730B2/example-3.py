"""US11493730B2/example-3: camera lens, 15 elements, 28 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 28 / 1.8
HALF_FIELD = 37.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.059, 1.5, (1.83481, 42.7)),  # 1
    (18.734, 6.57, None),
    (143.57, 3.72, (1.80518, 25.4)),
    (-51.393, 0.1, None),
    (-56.075, 1.35, (1.58913, 61.1)),  # 5
    (65.386, 11.39, None),
    (180.217, 6.16, (1.755, 52.3)),
    (-19.511, 1.2, (1.51742, 52.4)),
    (-162.37, 2.31, None),
    (40.195, 1.2, (1.84666, 23.8)),  # 10
    (19.211, 3.91, (1.51823, 58.9)),
    (53.641, 1.89, None),
    (INF, 8.26, None),  # 13: stop
    (28.338, 4.96, (1.83481, 42.7)),
    (-100.526, 0.5, None),  # 15
    (-174.847, 2.22, (1.755, 52.3)),
    (-46.525, 0.33, None),
    (-40.822, 1.2, (1.68893, 31.1)),
    (22.046, 4.85, None),
    (42.3, 4.16, (1.84666, 23.8)),  # 20
    (-83.103, 0.1, None),
    (36.525, 1.2, (2.001, 29.1)),
    (21.48, 0.1, None),
    (20.944, 7.54, (1.43875, 94.7)),
    (-42.909, 0.1, None),  # 25
    (-409.522, 1.2, (1.84666, 23.8)),
    (110.006, 4.93, None),
    (-26.949, 1.2, (1.854, 40.4)),
    (-83.777, 15.85, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 8.71643e-06, 4.80876e-09, 5.73527e-11),
    28: (0.0, -1.76678e-05, -1.00929e-08, -7.53781e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11493730B2/example-3")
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
