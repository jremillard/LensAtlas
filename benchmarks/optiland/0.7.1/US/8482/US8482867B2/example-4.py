"""US8482867B2/example-4: camera lens, 8 elements, 46.81 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 46.81 / 1.84
HALF_FIELD = 13.425

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.959, 2.27, (1.816, 46.62)),  # 1
    (-2188.347, 0.1, None),
    (44.474, 4.55, (1.59282, 68.63)),
    (-56.489, 1.0, (1.80518, 25.42)),
    (278.334, 1.65, None),  # 5
    (INF, 1.38, None),  # 6: stop
    (14.646, 2.19, (1.90366, 31.32)),
    (16.586, 2.18, None),
    (40.144, 0.99, (1.816, 46.62)),
    (15.23, 21.38, None),  # 10
    (91.406, 2.27, (1.7725, 49.6)),
    (-62.593, 0.2, None),
    (24.43, 4.297, (1.59282, 68.63)),
    (-70.331, 3.18, None),
    (-47.825, 1.0, (1.5927, 35.31)),  # 15
    (20.749, 8.99, None),
    (INF, 0.65, (1.51633, 64.14)),
    (INF, 0.85, None),
    (INF, 0.82, (1.54424, 70.86)),
    (INF, 0.76, (1.513, 61.08)),  # 20
    (INF, 1.08, (1.54424, 70.86)),
    (INF, 0.45, None),
    (INF, 0.8, (1.507, 63.38)),
    (INF, 0.75, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8482867B2/example-4")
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
