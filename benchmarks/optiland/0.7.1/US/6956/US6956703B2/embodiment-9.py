"""Endoscope objective, 5 elements, 1 mm, f/3.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.271739

ROWS = [  # radius, thickness, index
    (INF, 0.3693, 1.883),  # 1
    (0.8161, 0.6093, None),
    (3.763, 1.2002, 1.51633),
    (INF, 0.0554, None),
    (INF, 1.3848, 1.883),  # 5
    (-2.2449, 0.1662, None),
    (4.1581, 1.1078, 1.755),
    (-1.3663, 0.4062, 1.84666),
    (-6.4729, 0.1477, None),
    (INF, 1.1078, 1.494),  # 10
    (INF, 0.541, None),
    (INF, 0.7386, 1.883),
    (INF, 0.431442, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6956703B2/embodiment-9")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=58.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
