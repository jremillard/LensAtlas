"""US9671597B2/embodiment-3: camera lens, 16 elements, 17.1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21
EPD = 17.1 / 4
HALF_FIELD = 14.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (172.744, 2.5, (1.788, 47.37)),  # 1
    (81.144, 0.78, None),
    (80.286, 9.17, (1.43875, 94.94)),
    (505.373, 0.2, None),
    (98.978, 2.5, (1.51742, 52.43)),  # 5
    (68.083, 0.96, None),
    (69.238, 10.05, (1.43875, 94.94)),
    (368.951, 0.2, None),
    (82.756, 9.61, (1.43875, 94.94)),
    (5833.436, 6.436, None),  # 10
    (-104.036, 2.0, (1.59522, 67.73)),
    (211.482, 0.2, None),
    (86.251, 7.34, (1.8, 29.84)),
    (-50.501, 2.0, (1.7432, 49.34)),
    (33.103, 61.795, None),  # 15
    (-46.42, 1.5, (1.603, 65.44)),
    (16.928, 2.36, (1.85026, 32.27)),
    (30.729, 62.699, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 0.9, None),  # 20
    (INF, 3.5, None),  # 21: stop
    (75.345, 3.41, (1.497, 81.54)),
    (-86.106, 1.7, None),
    (70.964, 3.31, (1.497, 81.54)),
    (-117.159, 0.2, None),  # 25
    (41.75, 4.51, (1.497, 81.54)),
    (-45.32, 1.5, (1.834, 37.16)),
    (50.233, 1.71, None),
    (629.774, 1.5, (1.48749, 70.24)),
    (20.0, 5.48, (1.51742, 52.43)),  # 30
    (-63.386, 64.546, None),
    (INF, 3.5, (1.51633, 64.14)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9671597B2/embodiment-3")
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
