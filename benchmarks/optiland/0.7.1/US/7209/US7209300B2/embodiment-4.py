"""Camera lens, 10 elements, 8.24 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.41  # no value depends on it
DISTANCE = 252.251  # of the object

ROWS = [  # radius, thickness, index
    (35.883, 1.5, 1.804),  # 1
    (11.983, 4.77, None),
    (103.021, 2.86, 1.84666),
    (-44.561, 0.75, None),
    (56.033, 1.91, 1.7725),  # 5
    (11.249, 5.23, None),
    (30.793, 2.77, 1.80518),
    (10.823, 8.28, 1.8044),
    (-16.854, 8.84, None),
    (-8.411, 1.0, 1.64769),  # 10
    (12.738, 6.37, 1.7725),
    (-15.28, 0.1, None),
    (-215.261, 1.0, 1.84666),
    (18.113, 1.2, None),
    (112.47, 3.27, 1.7725),  # 15
    (-19.711, 0.1, None),
    (16.138, 3.53, 1.7725),
    (-164.421, 1.5, None),
    (INF, 0.75, 1.51633),
    (INF, 9.813857, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7209300B2/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
