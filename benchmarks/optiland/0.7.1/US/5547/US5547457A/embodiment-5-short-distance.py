"""Endoscope objective, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.25011
DISTANCE = 7.6023  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.5263, 1.883),  # 1
    (2.1544, 0.6433, None),
    (INF, 0.1754, None),
    (INF, 6.4327, 1.883),
    (INF, 0.0585, None),  # 5
    (5.5731, 0.5848, 1.84666),
    (INF, 0.4327, None),
    (INF, 0.0351, None),
    (INF, 0.5848, 1.51633),
    (-46.7626, 0.4912, None),  # 10
    (INF, 0.4678, 1.51633),
    (INF, 0.2339, None),
    (INF, 0.8187, 1.51633),
    (-3.6912, 0.269, None),
    (2.9041, 1.9415, 1.7725),  # 15
    (-2.9041, 0.4094, 1.78472),
    (9.2398, 0.7135, None),
    (INF, 0.7368, 1.51633),
    (INF, 0.026, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5547457A/embodiment-5-short-distance")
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
lens = build(ROWS, angle=60.344)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
