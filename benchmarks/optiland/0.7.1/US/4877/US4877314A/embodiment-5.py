"""Endoscope objective, 9 elements, 1 mm, f/2.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.374532

ROWS = [  # radius, thickness, index
    (INF, 0.1717, 1.51633),  # 1
    (-1.9275, 0.0258, None),
    (0.5198, 0.2986, 1.6516),
    (-1.8294, 0.0688, 1.80518),
    (1.9696, 0.2585, None),  # 5
    (-1.4308, 0.0286, 1.72916),
    (0.3148, 0.0572, None),
    (INF, 0.0057, None),
    (-0.664, 0.124, 1.58913),
    (-0.1236, 0.1192, 1.66998),  # 10
    (-0.4342, 0.1898, None),
    (4.0835, 0.1097, 1.8061),
    (-0.4992, 0.0143, None),
    (0.4058, 0.1812, 1.60311),
    (-0.4058, 0.0572, 1.80518),  # 15
    (0.6743, 0.2022, None),
    (INF, 0.0668, 1.56384),
    (INF, -0.005509, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4877314A/embodiment-5")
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
lens = build(ROWS, angle=6.549)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
