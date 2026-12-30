"""Endoscope objective, 6 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.4

ROWS = [  # radius, thickness, index
    (0.9491, 0.185, 1.6968),  # 1
    (INF, 0.0435, None),
    (INF, 0.6095, 1.8061),
    (INF, 0.0653, None),
    (-1.7941, 0.1088, 1.64769),  # 5
    (1.123, 0.0435, None),
    (INF, 0.1088, 1.51633),
    (INF, 0.2177, None),
    (-3.2788, 0.0871, 1.78472),
    (1.0923, 0.2177, 1.6968),  # 10
    (-0.6532, 0.0435, None),
    (0.7175, 0.283, 1.58913),
    (-0.5087, 0.0871, 1.78472),
    (-1.1008, 0.2815, None),
    (INF, 0.2177, 1.62004),  # 15
    (INF, 0.012448, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4877314A/embodiment-4")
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
lens = build(ROWS, angle=10.849)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
