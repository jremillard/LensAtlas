"""Endoscope objective, 2 elements, 1 mm, f/3.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.261097

ROWS = [  # radius, thickness, index
    (INF, 0.307, 1.7682),  # 1
    (INF, 0.1074, None),
    (-0.8597, 0.0015, None),
    (-0.8597, 0.5457, 1.883),
    (-0.8126, 0.1381, None),  # 5
    (1.4708, 0.5542, 1.72916),
    (INF, 0.046, None),
    (INF, 0.4605, 1.514),
    (INF, 0.2275, None),
    (INF, 0.6139, 1.51633),  # 10
    (INF, 0.01515, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US6134056A/embodiment-16")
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
lens = build(ROWS, angle=57.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
