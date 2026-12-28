"""US8482867B2/example-8: camera lens, 8 elements, 46.71 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 46.71 / 1.84
HALF_FIELD = 13.365

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.785, 3.75, (1.816, 46.62)),  # 1
    (-986.669, 0.1, None),
    (27.35, 4.56, (1.59282, 68.63)),
    (-110.314, 1.0, (2.00069, 25.46)),
    (126.007, 1.71, None),  # 5
    (INF, 1.38, None),  # 6: stop
    (49.88, 1.0, (1.5927, 35.31)),
    (25.474, 2.24, None),
    (-59.709, 0.99, (1.51742, 52.43)),
    (19.81, 13.91, None),  # 10
    (96.391, 2.81, (1.7725, 49.6)),
    (-61.003, 0.1, None),
    (43.033, 4.0, (1.59282, 68.63)),
    (-40.931, 6.64, None),
    (-32.349, 1.0, (1.7495, 35.28)),  # 15
    (143.481, 8.99, None),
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


lens = Optic("US8482867B2/example-8")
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
