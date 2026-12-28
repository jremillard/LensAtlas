"""US11256062B2/example-1: camera lens, 17 elements, 87.82 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 87.82 / 2.92
HALF_FIELD = 13.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (96.836, 4.87, (1.76385, 48.5)),  # 1
    (-220.851, 0.55, None),
    (57.376, 6.34, (1.497, 81.5)),
    (-107.096, 0.03, None),
    (-106.162, 1.3, (1.72825, 28.5)),  # 5
    (38.926, 0.3, None),
    (42.516, 4.61, (1.59282, 68.6)),
    (-620.513, 0.15, None),
    (40.421, 2.85, (1.72916, 54.7)),
    (164.248, 1.76, None),  # 10
    (-277.848, 0.9, (1.8707, 40.7)),
    (25.829, 4.07, None),
    (-43.761, 0.85, (1.72916, 54.7)),
    (39.787, 3.03, (1.95906, 17.5)),
    (-524.319, 16.87, None),  # 15
    (132.128, 5.64, (1.58313, 59.4)),
    (-27.93, 1.05, (2.0509, 26.9)),
    (-42.695, 1.9, None),
    (INF, 23.74, None),  # 19: stop
    (75.644, 0.95, (2.0509, 26.9)),  # 20
    (33.694, 5.84, (1.7725, 49.6)),
    (-62.013, 1.74, None),
    (45.773, 2.45, (1.72916, 54.7)),
    (136.036, 1.66, None),
    (74.978, 3.73, (1.8081, 22.8)),  # 25
    (-65.999, 1.0, (1.90043, 37.4)),
    (32.69, 17.63, None),
    (-28.701, 1.0, (1.738, 32.3)),
    (116.59, 0.15, None),
    (42.289, 6.84, (1.497, 81.5)),  # 30
    (-151.59, 20.02, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11256062B2/example-1")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
