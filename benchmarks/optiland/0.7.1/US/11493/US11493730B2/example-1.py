"""US11493730B2/example-1: camera lens, 16 elements, 24 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 24 / 1.4
HALF_FIELD = 42.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (59.322, 2.43, (2.0033, 28.3)),  # 1
    (29.96, 7.03, None),
    (65.214, 5.11, (2.0033, 28.3)),
    (57437.58, 0.1, None),
    (279.951, 2.0, (1.497, 81.5)),  # 5
    (21.819, 13.69, None),
    (104.64, 3.3, (2.0033, 28.3)),
    (-84.046, 0.1, None),
    (-123.59, 1.35, (1.58913, 61.1)),
    (49.294, 5.4, None),  # 10
    (-28.05, 1.35, (1.53172, 48.8)),
    (40.947, 6.62, (1.83481, 42.7)),
    (-40.305, 4.26, None),
    (311.122, 1.35, (1.963, 24.1)),
    (25.966, 7.31, (1.6779, 55.3)),  # 15
    (-66.718, 0.5, None),
    (INF, 9.65, None),  # 17: stop
    (35.178, 8.0, (1.755, 52.3)),
    (-111.684, 0.5, None),
    (-296.741, 1.35, (1.69895, 30.1)),  # 20
    (29.204, 4.91, None),
    (40.211, 4.44, (1.80518, 25.4)),
    (-172.747, 0.1, None),
    (86.897, 3.16, (1.43875, 94.7)),
    (-124.943, 0.1, None),  # 25
    (52.038, 1.35, (1.8081, 22.8)),
    (26.285, 0.81, None),
    (31.167, 2.88, (1.43875, 94.7)),
    (69.698, 4.5, None),
    (-57.029, 1.35, (1.854, 40.4)),  # 30
    (-231.103, 15.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 5.29359e-06, 7.9842e-09, -4.26039e-12),
    30: (0.0, -1.86747e-05, -1.50666e-08, -4.55141e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11493730B2/example-1")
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
