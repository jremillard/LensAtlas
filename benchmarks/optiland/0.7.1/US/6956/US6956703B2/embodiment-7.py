"""Endoscope objective, 5 elements, 1 mm, f/3.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.269542

ROWS = [  # radius, thickness, index
    (INF, 0.3641, 1.883),  # 1
    (0.841, 0.273, None),
    (2.048, 0.9101, 1.48749),
    (INF, 0.0546, None),
    (INF, 0.2184, None),  # 5
    (INF, 1.0558, 1.7725),
    (-1.5665, 0.1092, None),
    (2.5939, 1.0922, 1.72916),
    (-1.2742, 0.3641, 1.84666),
    (-20.5007, 0.6553, None),  # 10
    (INF, 0.7281, 1.883),
    (INF, 0.423693, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6956703B2/embodiment-7")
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
