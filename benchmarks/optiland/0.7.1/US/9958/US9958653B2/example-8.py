"""US9958653B2/example-8: camera lens, 12 elements, 17.53 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 17.53 / 1.42
HALF_FIELD = 36.025

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.0, 1.5, (1.59522, 67.74)),  # 1
    (16.786, 4.17, None),
    (51.357, 1.0, (1.497, 81.61)),
    (19.813, 2.49, None),
    (46.028, 3.31, (2.001, 29.13)),  # 5
    (-55.727, 1.0, (1.43875, 94.93)),
    (39.491, 6.62, None),
    (-25.698, 1.2, (1.80518, 25.42)),
    (27.71, 5.68, (1.497, 81.61)),
    (-24.016, 1.4, None),  # 10
    (INF, 1.0, None),  # 11: stop
    (108.354, 4.48, (2.001, 29.13)),
    (-29.617, 0.4, None),
    (24.807, 6.0, (1.59522, 67.74)),
    (-36.499, 1.2, (1.84666, 23.78)),  # 15
    (62.738, 2.1, None),
    (35.827, 1.2, (1.72903, 54.04)),
    (16.512, 5.5, None),
    (52.67, 4.64, (1.72903, 54.04)),
    (-23.182, 0.4, None),  # 20
    (123.676, 2.84, (1.84666, 23.78)),
    (37.648, 12.71, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.2602e-05, -7.50663e-08, 0.0),
    4: (0.0, -9.81172e-06, -9.11363e-08, 2.46376e-10),
    17: (0.0, -7.48122e-06, -1.48889e-07, 5.33611e-10),
    18: (0.0, 1.01588e-05, -1.82412e-07, 0.0),
    19: (0.0, 2.03136e-05, 2.24409e-08, 1.17085e-10),
    20: (0.0, 3.46499e-05, -5.41179e-08, 4.32985e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-8")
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
