"""Endoscope objective, 6 elements, 0.725 mm, f/5.189. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.139719
OBJECT_INDEX = 1.333

ROWS = [  # radius, thickness, index
    (INF, 0.27, 1.883),  # 1
    (0.703, 0.51, None),
    (-2.186, 0.31, 1.883),
    (INF, 0.03, None),
    (INF, 0.69, 1.56384),  # 5
    (-0.832, 0.08, None),
    (INF, 0.3, 1.521),
    (INF, 0.03, None),
    (INF, 0.5, 1.85026),
    (-2.194, 0.05, None),  # 10
    (3.597, 0.94, 1.72916),
    (-1.356, 0.3, 1.95906),
    (INF, 0.47, None),
    (INF, 1.19, 1.51633),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, front=1.0):
    lens = Optic("US10942348B2/example-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS, front=OBJECT_INDEX)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=70.2, front=OBJECT_INDEX)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
