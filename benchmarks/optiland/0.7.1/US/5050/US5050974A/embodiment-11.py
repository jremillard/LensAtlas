"""Endoscope objective, 7 elements, 1 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.2

ROWS = [  # radius, thickness, index
    (INF, 0.2595, 1.883),  # 1
    (0.5514, 0.3444, None),
    (3.168, 0.2595, 1.84666),
    (-3.7801, 0.1038, None),
    (INF, 0.1557, None),  # 5
    (2.8022, 0.1038, 1.84666),
    (1.1582, 0.4152, 1.51633),
    (-0.9899, 0.0519, None),
    (INF, 0.3633, 1.51633),
    (INF, 0.0519, None),  # 10
    (2.999, 0.2595, 1.6583),
    (-1.448, 0.0519, None),
    (INF, 0.2076, 1.51633),
    (INF, 0.2617, None),
    (-0.8532, 0.2076, 1.84666),  # 15
    (-19.2311, 0.3281, None),
    (2.6607, 0.4152, 1.7725),
    (-3.2189, 0.2076, None),
    (INF, 0.7784, 1.54814),
    (INF, 0.2076, 1.51633),  # 20
    (INF, -0.124705, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-11")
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
lens = build(ROWS, angle=42.56)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
