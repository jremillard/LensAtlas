"""US9405108B2/example-1: camera lens, 15 elements, 10 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 10 / 2.5
HALF_FIELD = 31.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.9343, 3.715, (1.62299, 58.16)),  # 1
    (INF, 0.107, None),
    (39.2386, 1.148, (1.618, 63.33)),
    (19.4267, 3.886, None),
    (61.3212, 0.966, (1.71299, 53.87)),  # 5
    (23.6763, 5.903, None),
    (-30.5448, 0.858, (1.618, 63.33)),
    (81.9992, 15.342, None),
    (INF, 0.971, (1.84661, 23.78)),
    (27.2828, 6.802, (1.72047, 34.71)),  # 10
    (-44.9101, 14.078, None),
    (35.6924, 3.256, (1.6727, 32.1)),
    (-164.3529, 5.921, None),
    (39.5138, 0.805, (1.497, 81.54)),
    (16.1272, 24.171, None),  # 15
    (INF, 8.985, None),  # 16: stop
    (132.4478, 2.145, (1.497, 81.54)),
    (-25.7826, 0.776, None),
    (-27.4801, 0.536, (1.61772, 49.81)),
    (27.4801, 0.579, None),  # 20
    (103.8717, 2.379, (1.48749, 70.23)),
    (-16.3936, 0.473, None),
    (-12.5784, 0.649, (1.7725, 49.6)),
    (52.1011, 3.203, (1.497, 81.54)),
    (-18.137, 3.093, None),  # 25
    (252.4568, 4.204, (1.497, 81.54)),
    (-18.6515, 0.269, None),
    (52.7115, 2.898, (1.497, 81.54)),
    (-52.7115, 9.661, None),
    (INF, 37.55, (1.51633, 64.14)),  # 30
    (INF, 1.609, (1.50847, 61.19)),
    (INF, 0.00281, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405108B2/example-1")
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
