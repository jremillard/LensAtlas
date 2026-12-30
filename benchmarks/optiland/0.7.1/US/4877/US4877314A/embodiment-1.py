"""Endoscope objective, 6 elements, 1 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.34965

ROWS = [  # radius, thickness, index
    (0.5396, 0.1202, 1.883),  # 1
    (INF, 0.018, None),
    (INF, 0.6612, 1.883),
    (INF, 0.012, None),
    (-0.1981, 0.0361, 1.72916),  # 5
    (0.4501, 0.0216, None),
    (INF, 0.0601, 1.883),
    (INF, 0.0422, None),
    (INF, 0.107, 1.72916),
    (-0.2371, 0.0505, 1.84666),  # 10
    (-0.342, 0.0156, None),
    (0.3881, 0.1286, 1.618),
    (-0.2807, 0.0361, 1.78472),
    (-1.0095, 0.1982, None),
    (INF, 0.0842, 1.51633),  # 15
    (INF, 0.003852, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4877314A/embodiment-1")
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
lens = build(ROWS, angle=4.831)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
