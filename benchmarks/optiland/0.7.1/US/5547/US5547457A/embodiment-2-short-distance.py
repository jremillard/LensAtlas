"""Endoscope objective, 7 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.249905
DISTANCE = 5.132  # of the object

ROWS = [  # radius, thickness, index
    (13.9304, 0.2566, 1.883),  # 1
    (0.9501, 0.3666, None),
    (INF, 0.1466, None),
    (INF, 1.6862, 1.883),
    (INF, 0.0806, None),  # 5
    (INF, 0.4692, 1.60342),
    (-1.6701, 0.0733, None),
    (INF, 1.2463, 1.883),
    (INF, 0.022, None),
    (INF, 0.3299, 1.883),  # 10
    (-90.7705, 0.11, None),
    (INF, 0.2933, 1.883),
    (INF, 0.022, None),
    (INF, 1.4663, 1.52),
    (INF, 0.022, None),  # 15
    (INF, 0.4399, 1.6228),
    (-2.6393, 0.0733, None),
    (2.2507, 0.9531, 1.65844),
    (-1.4355, 0.2786, 1.7552),
    (2.2507, 0.5572, None),  # 20
    (INF, 0.0, None),
    (2.8607, 0.5132, 1.7725),
    (INF, 0.9604, 1.54814),
    (INF, 0.2933, 1.52287),
    (INF, 0.013, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5547457A/embodiment-2-short-distance")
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
lens = build(ROWS, angle=49.784)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
