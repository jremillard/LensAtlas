"""Endoscope objective, 7 elements, 1 mm, f/3.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.253165

ROWS = [  # radius, thickness, index
    (INF, 0.3038, 1.883),  # 1
    (0.5711, 0.2248, None),
    (2.9769, 0.322, 1.84666),
    (-1.1896, 0.0608, None),
    (INF, 0.0608, None),  # 5
    (-1.2284, 0.1823, 1.80518),
    (1.6768, 0.6379, 1.51633),
    (-0.7874, 0.0608, None),
    (5.5207, 0.158, 1.84666),
    (1.7339, 0.8202, 1.51633),  # 10
    (-1.7339, 0.1276, None),
    (INF, 0.243, 1.51633),
    (INF, 0.4253, 1.52),
    (INF, 0.4192, None),
    (2.2345, 0.6987, 1.51603),  # 15
    (19.8755, 0.0425, None),
    (INF, 0.243, 1.51633),
    (INF, 0.243, None),
    (INF, 0.9118, 1.54869),
    (INF, 0.243, 1.51633),  # 20
    (INF, -0.152693, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-14")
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
lens = build(ROWS, angle=66.549)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
