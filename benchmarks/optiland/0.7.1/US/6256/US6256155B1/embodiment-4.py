"""Endoscope objective, 3 elements, 0.641 mm, f/3.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.174185

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.883),  # 1
    (1.1258, 0.7185, None),
    (INF, 4.039, 1.883),
    (INF, 0.2, None),
    (INF, 0.05, None),  # 5
    (1.8193, 0.4992, 1.883),
    (INF, 0.0491, None),
    (INF, 0.4, 1.52287),
    (INF, 0.03, None),
    (INF, 0.62, 1.514),  # 10
    (INF, 0.1, None),
    (-10.5214, 0.439, 1.83481),
    (-2.1984, 0.8591, None),
    (INF, 0.5, 1.51633),
    (INF, 0.4, 1.51633),  # 15
    (INF, 0.0508146, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6256155B1/embodiment-4")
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
