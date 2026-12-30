"""Endoscope objective, 6 elements, 1 mm, f/2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.396825

ROWS = [  # radius, thickness, index
    (0.805, 0.1778, 1.51633),  # 1
    (INF, 0.0252, None),
    (INF, 1.1242, 1.883),
    (INF, 0.0098, None),
    (-1.4451, 0.056, 1.51633),  # 5
    (1.4451, 0.0462, None),
    (INF, 0.07, 1.883),
    (INF, 0.2542, None),
    (INF, 0.2268, 1.72916),
    (-0.3801, 0.0742, 1.84666),  # 10
    (-0.56, 0.021, None),
    (0.763, 0.2786, 1.58913),
    (-0.4298, 0.0868, 1.84666),
    (-0.966, 0.2008, None),
    (INF, 0.098, 1.51633),  # 15
    (INF, 0.004055, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4877314A/embodiment-2")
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
lens = build(ROWS, angle=9.806)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
