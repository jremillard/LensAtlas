"""Endoscope objective, 5 elements, 1 mm, f/7.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.141643

ROWS = [  # radius, thickness, index
    (8.0788, 0.4697, 1.88815),  # 1
    (0.7513, 0.5966, None),
    (37.936, 1.0292, 1.93429),
    (-20.8171, 0.0843, None),
    (INF, 0.0723, None),  # 5
    (16.5048, 1.4805, 1.81078),
    (-1.7275, 0.1204, None),
    (5.0185, 1.2405, 1.68082),
    (-1.1734, 0.3734, 1.85504),
    (-4.8178, 0.9778, None),  # 10
    (INF, 1.7298, 1.51825),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US8098441B2/embodiment-9")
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
lens = build(ROWS, angle=77.225)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
