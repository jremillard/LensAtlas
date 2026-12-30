"""Endoscope objective, 6 elements, 1 mm, f/2.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.3861

ROWS = [  # radius, thickness, index
    (7.7504, 0.3347, 1.51633),  # 1
    (INF, 0.0474, None),
    (INF, 2.1165, 1.883),
    (INF, 0.0185, None),
    (-26.3574, 0.1054, 1.51633),  # 5
    (26.3574, 0.087, None),
    (INF, 0.1318, 1.883),
    (INF, 0.4264, None),
    (INF, 0.427, 1.72916),
    (-0.7156, 0.1397, 1.84666),  # 10
    (-1.0543, 0.0395, None),
    (1.4365, 0.5245, 1.58913),
    (-0.8092, 0.1634, 1.84666),
    (-1.8187, 0.4302, None),
    (INF, 0.1845, 1.51633),  # 15
    (INF, 0.00793, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4877314A/embodiment-3")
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
lens = build(ROWS, angle=17.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
