"""US8482867B2/example-1: camera lens, 8 elements, 39.52 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 39.52 / 1.84
HALF_FIELD = 15.705

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.765, 3.43, (1.816, 46.62)),  # 1
    (4789.512, 0.1, None),
    (22.665, 5.15, (1.59282, 68.63)),
    (-68.251, 1.0, (2.00069, 25.46)),
    (360.227, 1.33, None),  # 5
    (INF, 1.38, None),  # 6: stop
    (108.885, 1.0, (1.5927, 35.31)),
    (21.893, 1.78, None),
    (-67.118, 0.99, (1.51823, 58.9)),
    (17.207, 10.16, None),  # 10
    (67.696, 2.46, (1.7725, 49.6)),
    (-50.277, 0.1, None),
    (39.865, 3.67, (1.59282, 68.63)),
    (-32.036, 3.54, None),
    (-27.971, 1.0, (1.5927, 35.31)),  # 15
    (102.879, 8.99, None),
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


lens = Optic("US8482867B2/example-1")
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
