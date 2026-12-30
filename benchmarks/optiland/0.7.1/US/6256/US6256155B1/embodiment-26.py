"""Endoscope objective, 2 elements, 0.634 mm, f/3.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.165969

ROWS = [  # radius, thickness, index
    (INF, 0.25, 1.883),  # 1
    (1.2811, 0.5287, None),
    (INF, 3.563, 1.883),
    (INF, 0.1, None),
    (INF, 0.1, None),  # 5
    (-9.4131, 1.0028, 1.83481),
    (-1.1013, 0.1, None),
    (INF, 0.4, 1.52287),
    (INF, 1.1204, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.4, 1.51633),
    (INF, 0.0637148, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6256155B1/embodiment-26")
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
lens = build(ROWS, angle=49.95)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
