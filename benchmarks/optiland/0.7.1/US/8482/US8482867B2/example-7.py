"""US8482867B2/example-7: camera lens, 8 elements, 46.63 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 46.63 / 1.84
HALF_FIELD = 13.495

ROWS = [  # radius, thickness, (index, Abbe number)
    (42.023, 3.3, (1.816, 46.62)),  # 1
    (-565.225, 0.1, None),
    (41.851, 4.49, (1.59282, 68.62)),
    (-71.032, 1.0, (2.00069, 25.46)),
    (120.818, 2.1, None),  # 5
    (INF, 1.91, None),  # 6: stop
    (-263.487, 1.0, (1.51742, 52.43)),
    (18.674, 3.0, (1.80518, 25.42)),
    (20.594, 21.41, None),
    (60.394, 3.04, (1.816, 46.62)),  # 10
    (-45.96, 0.1, None),
    (26.632, 4.91, (1.59282, 68.62)),
    (115.266, 4.04, None),
    (-65.825, 1.0, (1.74077, 27.79)),
    (26.799, 9.0, None),  # 15
    (INF, 0.65, (1.51633, 64.14)),
    (INF, 0.85, None),
    (INF, 0.82, (1.54424, 70.86)),
    (INF, 0.76, (1.513, 61.08)),
    (INF, 1.08, (1.54424, 70.86)),  # 20
    (INF, 0.45, None),
    (INF, 0.8, (1.507, 63.38)),
    (INF, 0.75, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8482867B2/example-7")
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
