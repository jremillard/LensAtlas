"""Endoscope objective, 5 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.249916
DISTANCE = 22.2094  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.5178, 1.883),  # 1
    (2.1197, 0.6329, None),
    (INF, 0.1726, None),
    (INF, 6.3291, 1.883),
    (INF, 0.0575, None),  # 5
    (5.4833, 0.5754, 1.84666),
    (INF, 0.4258, None),
    (INF, 0.0345, None),
    (INF, 0.4603, 1.51633),
    (INF, 0.5984, None),  # 10
    (INF, 0.4603, 1.51633),
    (INF, 0.2301, None),
    (INF, 0.8055, 1.51633),
    (-3.6318, 0.2647, None),
    (2.8573, 1.9102, 1.7725),  # 15
    (-2.8573, 0.4028, 1.78472),
    (9.0909, 0.702, None),
    (INF, 0.725, 1.51633),
    (INF, 0.046, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5547457A/embodiment-5")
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
lens = build(ROWS, angle=59.743)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
