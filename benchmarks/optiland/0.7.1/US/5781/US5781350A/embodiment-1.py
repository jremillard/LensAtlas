"""Endoscope objective, 5 elements, 1.69 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.301786

ROWS = [  # radius, thickness, index
    (INF, 0.72, 1.883),  # 1
    (1.004, 0.05, None),
    (INF, 0.02, None),
    (5.325, 1.43, 1.7865),
    (-1.061, 0.06, None),  # 5
    (19.642, 1.21, 1.6516),
    (-1.073, 0.3, 1.84666),
    (-2.355, 0.05, None),
    (3.462, 0.3, 1.61293),
    (1.657, 0.87, None),  # 10
    (INF, 0.5, 1.524),
    (INF, 1.0, 1.53996),
    (INF, -0.007186, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5781350A/embodiment-1")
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
lens = build(ROWS, angle=54.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
