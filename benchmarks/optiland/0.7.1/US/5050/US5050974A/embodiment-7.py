"""Endoscope objective, 6 elements, 1 mm, f/4.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.211416

ROWS = [  # radius, thickness, index
    (INF, 0.2964, 1.883),  # 1
    (0.5733, 0.2359, None),
    (-8.1777, 0.4149, 1.76182),
    (-1.0023, 0.0593, None),
    (INF, 0.6944, None),  # 5
    (-3.3322, 0.2559, 1.72916),
    (-1.0387, 0.0593, None),
    (INF, 0.2371, 1.51633),
    (INF, 0.0593, None),
    (INF, 0.4149, 1.52),  # 10
    (INF, 0.0593, None),
    (3.3312, 0.8416, 1.51633),
    (-0.9211, 0.2323, 1.84666),
    (-6.2157, 0.2744, None),
    (2.707, 0.4742, 1.883),  # 15
    (INF, 0.8892, 1.54814),
    (INF, 0.2371, 1.51633),
    (INF, -0.107742, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-7")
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
lens = build(ROWS, angle=45.935)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
