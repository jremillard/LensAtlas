"""Endoscope objective, 5 elements, 0.321 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.0160447

ROWS = [  # radius, thickness, index
    (INF, 0.0886, 1.883),  # 1
    (0.3152, 0.1196, None),
    (INF, 0.0443, None),
    (INF, 0.6868, 1.84666),
    (INF, 0.0775, None),  # 5
    (-2.9903, 0.1772, 1.84666),
    (-0.6927, 0.0066, None),
    (INF, 0.0886, 1.883),
    (INF, 0.0576, None),
    (INF, 0.0886, 1.51633),  # 10
    (INF, 0.0443, None),
    (-2.185, 0.0665, 1.78472),
    (0.5047, 0.3434, 1.6968),
    (-0.8824, 0.2437, None),
    (1.163, 0.926, 1.72916),  # 15
    (INF, 0.1772, 1.54814),
    (INF, 0.3545, 1.514),
    (INF, 0.1661, 1.497),
    (INF, 0.041, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6206825B1/embodiment-6")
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
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
