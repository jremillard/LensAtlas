"""Endoscope objective, 7 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.249962
DISTANCE = 9.3677  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.2049, 1.883),  # 1
    (-5.892, 0.1171, None),
    (1.6246, 0.2804, 1.72),
    (-2.4772, 0.1244, 1.51633),
    (1.1555, 0.1464, None),  # 5
    (-1.7339, 0.2927, 1.51633),
    (-6.7785, 0.0176, None),
    (INF, 0.1874, None),
    (INF, 0.2518, 1.883),
    (-1.4824, 0.1171, None),  # 10
    (1.2477, 0.4684, 1.60311),
    (-0.6475, 0.1756, 1.84666),
    (-1.0785, 0.2108, None),
    (INF, 0.3513, 1.51633),
    (INF, 0.01, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5547457A/embodiment-7-short-distance")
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
lens = build(ROWS, angle=15.05)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
