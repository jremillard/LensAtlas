"""US8482867B2/example-2: camera lens, 9 elements, 44.78 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 44.78 / 1.84
HALF_FIELD = 14.035

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.872, 3.96, (1.816, 46.62)),  # 1
    (-590.823, 0.1, None),
    (21.656, 3.5, (1.60311, 60.64)),
    (35.232, 2.46, None),
    (140.222, 1.0, (1.64769, 33.79)),  # 5
    (17.832, 5.47, None),
    (-22.616, 1.0, (1.58144, 40.75)),
    (89.969, 2.05, None),
    (INF, 2.01, None),  # 9: stop
    (-178.438, 3.03, (1.7725, 49.6)),  # 10
    (-25.617, 3.73, None),
    (22.919, 3.5, (1.4565, 90.27)),
    (328.581, 11.88, None),
    (-127.951, 3.2, (1.8, 29.84)),
    (67.776, 3.43, (1.7725, 49.6)),  # 15
    (-34.18, 6.45, None),
    (-16.934, 1.0, (1.51742, 52.43)),
    (-33.85, 8.99, None),
    (INF, 0.65, (1.51633, 64.14)),
    (INF, 0.85, None),  # 20
    (INF, 0.82, (1.54424, 70.86)),
    (INF, 0.76, (1.513, 61.08)),
    (INF, 1.08, (1.54424, 70.86)),
    (INF, 0.45, None),
    (INF, 0.8, (1.507, 63.38)),  # 25
    (INF, 0.75, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8482867B2/example-2")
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
