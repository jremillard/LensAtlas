"""US11353689B2/embodiment-5: camera lens, 14 elements, 80.54 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 80.54 / 1.85
HALF_FIELD = 19.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (88.641, 4.087, (1.90525, 35.04)),  # 1
    (137.907, 1.5, None),
    (57.904, 7.5, (1.883, 40.76)),
    (102.502, 0.4, None),
    (36.069, 7.571, (1.53775, 74.7)),  # 5
    (205.098, 3.5, (1.738, 32.33)),
    (27.383, 6.347, None),
    (500.0, 12.5, (1.53775, 74.7)),
    (-43.999, 3.5, (1.717, 47.93)),
    (-117.867, 1.214, None),  # 10
    (INF, 3.605, None),  # 11: stop
    (-56.006, 1.5, (1.54072, 47.23)),
    (96.005, 9.5, (1.8515, 40.78)),
    (-62.793, 1.709, None),
    (-64.876, 3.0, (1.69895, 30.13)),  # 15
    (1152.249, 9.137, (1.883, 40.76)),
    (-144.453, 0.903, None),
    (-469.509, 4.01, (1.618, 63.33)),
    (-84.297, 1.488, None),
    (148.263, 8.841, (1.883, 40.76)),  # 20
    (-36.343, 2.358, (1.62004, 36.26)),
    (117.961, 7.195, None),
    (-35.0, 2.5, (1.54072, 47.23)),
    (-112.159, 18.7, None),
    (INF, 1.8, (1.5168, 64.2)),  # 25
    (INF, 0.5, None),
    (INF, 0.046307, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11353689B2/embodiment-5")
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
