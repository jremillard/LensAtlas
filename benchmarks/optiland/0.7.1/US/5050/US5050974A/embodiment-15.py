"""Endoscope objective, 6 elements, 1 mm, f/6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.147059

ROWS = [  # radius, thickness, index
    (INF, 0.2939, 1.883),  # 1
    (0.5526, 0.2939, None),
    (10.556, 0.2352, 1.84666),
    (-1.355, 0.1451, None),
    (INF, 0.6146, None),  # 5
    (-2.7945, 0.459, 1.6228),
    (-1.1248, 0.0588, None),
    (10.0688, 0.8628, 1.51633),
    (-0.9345, 0.1293, 1.84666),
    (-2.6316, 0.1047, None),  # 10
    (2.2906, 0.6761, 1.6968),
    (INF, 0.0176, None),
    (INF, 0.2352, 1.51633),
    (INF, 0.0176, None),
    (INF, 0.6467, 1.52),  # 15
    (INF, 0.3527, None),
    (INF, 0.8818, 1.54869),
    (INF, 0.2352, 1.51633),
    (INF, -0.159843, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-15")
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
lens = build(ROWS, angle=66.501)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
