"""Endoscope objective, 8 elements, 1 mm, f/4.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.204499

ROWS = [  # radius, thickness, index
    (INF, 0.2885, 1.883),  # 1
    (0.4627, 0.3789, None),
    (-1.5369, 0.4039, 1.76182),
    (-0.6422, 0.0577, 1.60729),
    (-1.3542, 0.0577, None),  # 5
    (INF, 0.2308, None),
    (-11.553, 0.2597, 1.72916),
    (-1.0497, 0.0769, None),
    (6.3392, 0.2613, 1.51633),
    (-3.2683, 0.0577, None),  # 10
    (INF, 0.4616, 1.51633),
    (INF, 0.4039, 1.52),
    (INF, 0.0577, None),
    (-18.4805, 0.258, 1.84666),
    (0.7943, 0.8656, 1.51633),  # 15
    (14.3791, 0.4365, None),
    (2.263, 0.4616, 1.883),
    (INF, 0.8656, 1.54814),
    (INF, 0.03870872, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-8")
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
lens = build(ROWS, angle=56.8)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
