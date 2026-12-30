"""Endoscope objective, 5 elements, 0.703 mm, f/4.996. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.140713
OBJECT_INDEX = 1.333

ROWS = [  # radius, thickness, index
    (INF, 0.25, 1.7682),  # 1
    (0.6, 0.5, None),
    (-5.48, 0.34, 2.0033),
    (INF, 0.03, None),
    (INF, 0.91, 1.64),  # 5
    (-0.836, 0.05, None),
    (INF, 0.3, 1.521),
    (INF, 0.05, None),
    (2.248, 1.05, 1.57099),
    (-0.97, 0.3, 1.95906),  # 10
    (-1.89, 0.47, None),
    (INF, 1.19, 1.51633),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, front=1.0):
    lens = Optic("US10942348B2/example-1")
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
lens = build(ROWS, angle=69.75, front=OBJECT_INDEX)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
