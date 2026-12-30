"""Endoscope objective, 7 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.250017
DISTANCE = 10.3374  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.2872, 1.883),  # 1
    (0.8902, 0.4307, None),
    (INF, 0.5528, None),
    (INF, 0.7897, 1.6393),
    (-1.5549, 0.4666, None),  # 5
    (68.4235, 0.323, 1.883),
    (INF, 0.1077, None),
    (INF, 0.2872, 1.883),
    (INF, 0.0215, None),
    (INF, 1.4358, 1.52),  # 10
    (INF, 0.0215, None),
    (INF, 0.4307, 1.6228),
    (-2.5844, 0.0718, None),
    (2.2039, 0.9332, 1.65844),
    (-1.4056, 0.2728, 1.7552),  # 15
    (2.2039, 0.5456, None),
    (INF, 0.0, None),
    (2.8011, 0.5025, 1.7725),
    (INF, 0.9404, 1.54814),
    (INF, 0.2872, 1.52287),  # 20
    (INF, 0.011, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5547457A/embodiment-1-short-distance")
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
lens = build(ROWS, angle=50.17)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
