"""US8482867B2/example-10: camera lens, 7 elements, 47.46 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 47.46 / 1.84
HALF_FIELD = 13.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.21, 4.85, (1.816, 46.62)),  # 1
    (-696.429, 0.1, None),
    (38.546, 6.04, (1.59282, 68.62)),
    (-69.68, 1.0, (2.00069, 25.46)),
    (79.121, 2.2, None),  # 5
    (INF, 1.89, None),  # 6: stop
    (-84.999, 0.79, (1.497, 81.54)),
    (22.376, 19.64, None),
    (183.082, 2.05, (1.816, 46.62)),
    (-53.617, 0.1, None),  # 10
    (30.944, 4.65, (1.59282, 68.62)),
    (-71.308, 7.41, None),
    (-41.882, 1.0, (1.72151, 29.23)),
    (40.015, 8.94, None),
    (INF, 0.65, (1.51633, 64.14)),  # 15
    (INF, 0.85, None),
    (INF, 0.82, (1.54424, 70.86)),
    (INF, 0.76, (1.513, 61.08)),
    (INF, 1.08, (1.54424, 70.86)),
    (INF, 0.45, None),  # 20
    (INF, 0.8, (1.507, 63.38)),
    (INF, 0.75, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8482867B2/example-10")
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
