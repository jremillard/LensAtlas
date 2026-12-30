"""Endoscope objective, 3 elements, 0.641 mm, f/5.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.123745

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.883),  # 1
    (1.3303, 0.6927, None),
    (INF, 0.4, 1.52287),
    (INF, 0.03, None),
    (INF, 4.039, 1.883),  # 5
    (INF, 0.2, None),
    (INF, 0.05, None),
    (2.1515, 1.1537, 1.883),
    (INF, 0.03, None),
    (INF, 0.4, 1.52287),  # 10
    (INF, 0.03, None),
    (INF, 0.4, 1.514),
    (INF, 0.03, None),
    (INF, 0.6911, 1.883),
    (-2.1528, 0.7187, None),  # 15
    (INF, 0.6, 1.51633),
    (INF, 0.4, 1.51633),
    (INF, 0.05408517, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6256155B1/embodiment-9")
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
lens = build(ROWS, angle=50.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
