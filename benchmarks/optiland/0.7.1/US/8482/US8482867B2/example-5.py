"""US8482867B2/example-5: camera lens, 8 elements, 49 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 49 / 1.84
HALF_FIELD = 12.765

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.881, 4.04, (1.816, 46.62)),  # 1
    (-585.377, 0.1, None),
    (30.078, 4.81, (1.59282, 68.63)),
    (-105.483, 1.0, (2.00069, 25.46)),
    (124.383, 1.76, None),  # 5
    (INF, 1.38, None),  # 6: stop
    (49.317, 1.0, (1.5927, 35.31)),
    (28.403, 2.24, None),
    (-65.163, 0.99, (1.51742, 52.43)),
    (21.202, 16.58, None),  # 10
    (61.511, 3.13, (1.7725, 49.6)),
    (-58.914, 0.1, None),
    (50.956, 3.37, (1.59282, 68.63)),
    (-57.226, 7.18, None),
    (-34.734, 1.0, (1.85026, 32.27)),  # 15
    (114.221, 8.98, None),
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


lens = Optic("US8482867B2/example-5")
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
