"""Endoscope objective, 5 elements, 1.001 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.250137
DISTANCE = 71.8422  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4237, 1.883),  # 1
    (1.1197, 0.5614, None),
    (1.5074, 0.7415, 1.80518),
    (INF, 0.5297, None),
    (INF, 0.0, None),  # 5
    (INF, 0.5297, 1.51633),
    (INF, 0.339, None),
    (INF, 0.4555, 1.883),
    (-2.6822, 0.2119, None),
    (2.2574, 0.8475, 1.60311),  # 10
    (-1.1716, 0.3178, 1.84666),
    (-1.9513, 0.3814, None),
    (INF, 0.6356, 1.51633),
    (INF, 0.038, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5547457A/embodiment-4")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
lens = build(ROWS, angle=29.826)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
