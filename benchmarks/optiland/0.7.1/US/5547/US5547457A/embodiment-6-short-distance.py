"""Endoscope objective, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.249936
DISTANCE = 8.3464  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.3797, 1.883),  # 1
    (2.2152, 3.3102, None),
    (2.2785, 0.4747, 1.51633),
    (INF, 0.019, None),
    (INF, 0.4304, None),  # 5
    (INF, 0.3797, 1.883),
    (11.1652, 0.5506, None),
    (INF, 0.2532, 1.51633),
    (INF, 0.1266, None),
    (INF, 0.6646, 1.51633),  # 10
    (-2.6582, 0.2215, None),
    (2.2266, 1.5823, 1.72916),
    (-1.943, 0.3291, 1.84666),
    (25.9835, 0.5443, None),
    (INF, 0.7848, 1.51633),  # 15
    (INF, 0.016, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5547457A/embodiment-6-short-distance")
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
lens = build(ROWS, angle=46.217)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
