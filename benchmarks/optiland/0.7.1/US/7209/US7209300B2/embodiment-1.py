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
DISTANCE = 253.55  # of the object

ROWS = [  # radius, thickness, index
    (29.944, 1.5, 1.7725),  # 1
    (10.452, 4.63, None),
    (87.837, 2.78, 1.80518),
    (-42.638, 0.1, None),
    (38.544, 1.2, 1.7725),  # 5
    (10.806, 6.17, None),
    (37.244, 8.01, 1.8044),
    (-9.598, 1.0, 1.84666),
    (-15.388, 8.12, None),
    (-8.302, 1.0, 1.6668),  # 10
    (15.113, 6.82, 1.7725),
    (-13.982, 0.1, None),
    (72.345, 1.0, 1.84666),
    (16.246, 1.4, None),
    (113.193, 3.33, 1.618),  # 15
    (-20.498, 0.1, None),
    (16.477, 4.0, 1.7725),
    (-218.833, 1.5, None),
    (INF, 0.75, 1.51633),
    (INF, 9.800524, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7209300B2/embodiment-1")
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
