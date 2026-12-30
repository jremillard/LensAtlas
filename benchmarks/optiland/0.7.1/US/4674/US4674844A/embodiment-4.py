"""Endoscope objective, 6 elements, 1 mm, f/3.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26455

ROWS = [  # radius, thickness, index
    (INF, 0.2533, 1.51633),  # 1
    (0.6947, 1.2665, None),
    (1.1738, 0.2533, 1.741),
    (-9.5318, 0.0507, None),
    (INF, 0.0507, None),  # 5
    (1.7243, 0.5572, 1.51633),
    (-0.522, 0.2026, 1.80518),
    (-0.9198, 0.4008, None),
    (-0.547, 0.2026, 1.5927),
    (1.9496, 0.4559, 1.8061),  # 10
    (-2.4895, 0.377132, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4674844A/embodiment-4")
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
