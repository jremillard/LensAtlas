"""Endoscope objective, 5 elements, 1.69 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.301786

ROWS = [  # radius, thickness, index
    (INF, 1.35, 1.883),  # 1
    (1.407, 0.07, None),
    (INF, 0.02, None),
    (INF, 1.27, 1.7725),
    (-1.158, 0.05, None),  # 5
    (7.916, 0.3, 1.80518),
    (1.72, 0.91, 1.72916),
    (-2.782, 0.05, None),
    (2.841, 0.3, 1.7555),
    (1.497, 0.83, None),  # 10
    (INF, 0.5, 1.524),
    (INF, 1.0, 1.53996),
    (INF, -0.002385705, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5781350A/embodiment-3")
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
lens = build(ROWS, angle=54.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
