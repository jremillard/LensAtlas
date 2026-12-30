"""US7054069B1: projector zoom with room for a prism, 23 mm, F/2.3, table 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 19
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (387.565, 8.0, 1.76166),  # 1
    (INF, 1.0, None),
    (127.008, 5.0, 1.51872),
    (49.046, 17.0, None),
    (-245.05, 5.0, 1.51872),  # 5
    (61.215, 30.362, None),
    (-94.94, 9.0, 1.51872),
    (-61.215, 37.84, None),
    (INF, 5.0, 1.76166),
    (94.94, 4.6, None),  # 10
    (INF, 8.0, 1.76166),
    (-94.94, 1.0, None),
    (86.94, 6.0, 1.76166),
    (142.219, 41.24, None),
    (-52.112, 6.0, 1.51872),  # 15
    (-42.17, 1.0, None),
    (42.17, 8.0, 1.51872),
    (INF, 2.0, None),
    (INF, 5.1, None),
    (42.17, 4.0, 1.76166),  # 20
    (24.731, 8.0, None),
    (-20.332, 4.0, 1.76166),
    (127.008, 11.0, 1.51872),
    (-29.955, 1.0, None),
    (INF, 7.1, 1.70042),  # 25
    (-54.003, 1.0, None),
    (98.09, 7.8, 1.70042),
    (-98.09, 44.216, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7054069B1/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
