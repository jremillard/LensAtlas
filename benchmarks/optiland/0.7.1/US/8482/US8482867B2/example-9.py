"""US8482867B2/example-9: camera lens, 8 elements, 46.95 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 46.95 / 1.84
HALF_FIELD = 13.415

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.728, 3.63, (1.816, 46.62)),  # 1
    (-296.362, 0.1, None),
    (28.253, 5.23, (1.59282, 68.62)),
    (-77.351, 1.0, (1.84666, 23.78)),
    (-6928.538, 1.0, (1.5927, 35.31)),  # 5
    (34.493, 3.44, None),
    (INF, 1.96, None),  # 7: stop
    (-98.588, 0.99, (1.497, 81.54)),
    (22.343, 18.82, None),
    (102.097, 2.78, (1.755, 52.32)),  # 10
    (-54.433, 0.1, None),
    (30.424, 3.96, (1.59282, 68.63)),
    (-69.822, 5.79, None),
    (-43.217, 1.0, (1.68893, 31.07)),
    (36.958, 8.98, None),  # 15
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


lens = Optic("US8482867B2/example-9")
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
