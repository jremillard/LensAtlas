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
DISTANCE = 252.921  # of the object

ROWS = [  # radius, thickness, index
    (31.514, 1.53, 1.7725),  # 1
    (10.902, 4.55, None),
    (102.28, 2.77, 1.80518),
    (-43.35, 0.1, None),
    (33.5, 1.48, 1.7725),  # 5
    (10.968, 6.53, None),
    (43.58, 8.01, 1.8044),
    (-10.075, 1.04, 1.84666),
    (-15.658, 8.25, None),
    (-8.369, 1.0, 1.6668),  # 10
    (14.0, 6.72, 1.7725),
    (-14.248, 0.11, None),
    (69.32, 1.0, 1.84666),
    (16.256, 1.44, None),
    (152.24, 3.34, 1.618),  # 15
    (-19.85, 0.1, None),
    (16.331, 4.18, 1.7725),
    (-184.409, 1.5, None),
    (INF, 0.75, 1.51633),
    (INF, 9.798921, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7209300B2/embodiment-3")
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
