"""Endoscope objective, 5 elements, 1 mm, f/3.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.273224

ROWS = [  # radius, thickness, index
    (INF, 0.3592, 1.883),  # 1
    (0.8188, 0.5567, None),
    (1.5696, 1.1562, 1.514),
    (INF, 0.0539, None),
    (INF, 1.2571, 1.883),  # 5
    (-2.6256, 0.2155, None),
    (2.6054, 1.4367, 1.755),
    (-1.329, 0.449, 1.92286),
    (-5.1462, 0.5397, None),
    (INF, 0.7184, 1.51633),  # 10
    (INF, 0.404791, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6956703B2/embodiment-5")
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
lens = build(ROWS, angle=57.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
