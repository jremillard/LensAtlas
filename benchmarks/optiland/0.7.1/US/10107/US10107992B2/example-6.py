"""US10107992B2/example-6: telephoto lens, 19 elements, 294 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 294 / 4.08
HALF_FIELD = 2.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.0, 8.0, (1.48749, 70.23)),  # 1
    (190.479, 30.5, None),
    (275.922, 4.66, (1.497, 81.54)),
    (1341.851, 26.0, None),
    (96.636, 3.2, (1.83481, 42.71)),  # 5
    (58.2, 9.57, (1.497, 81.54)),
    (2218.64, 0.2, None),
    (76.585, 9.39, (1.43875, 94.93)),
    (-156.187, 2.6, (1.755, 52.32)),
    (163.211, 30.47, None),  # 10
    (204.208, 3.0, (1.691, 54.82)),
    (53.155, 6.0, (1.57135, 52.97)),
    (-239.111, 2.68, None),
    (INF, 21.85, None),  # 14: stop
    (632.607, 2.03, (1.85478, 24.8)),  # 15
    (-95.464, 0.9, (1.755, 52.32)),
    (34.618, 22.0, None),
    (29.238, 1.85, (1.85478, 24.8)),
    (22.213, 6.0, (1.48749, 70.23)),
    (-96.295, 3.1, None),  # 20
    (100.398, 3.18, (1.85478, 24.8)),
    (-45.43, 0.9, (1.72916, 54.68)),
    (24.049, 3.79, None),
    (-34.481, 0.9, (1.6968, 55.53)),
    (46.16, 3.3, None),  # 25
    (57.204, 6.85, (1.603, 65.44)),
    (-28.719, 1.6, (1.834, 37.16)),
    (-56.678, 0.64, None),
    (48.06, 10.0, (1.6134, 44.27)),
    (-24.953, 1.5, (1.69895, 30.13)),  # 30
    (-83.25, 26.79, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10107992B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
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
