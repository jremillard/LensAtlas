"""Zoom lens, 14 elements, 1 to 5.6 mm, f/1.2 to 1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.1382, 2.0793, 0.3093, 0.587751),
    2: (2.07853, 0.3254, 0.1228, 0.586916),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (7.47, 0.129, 1.80518),  # 1
        (3.339, 0.688, 1.51633),
        (-11.535, 0.016, None),
        (2.809, 0.494, 1.60311),
        (14.059, d5, None),  # 5
        (6.826, 0.086, 1.6968),
        (1.24, 0.371, None),
        (-1.576, 0.086, 1.6968),
        (1.62, 0.322, 1.84666),
        (16.384, d10, None),  # 10
        (-3.168, 0.086, 1.6968),
        (55.988, d12, None),
        (32.126, 0.483, 1.713),
        (-2.137, 0.107, None),
        (INF, 0.215, None),  # 15
        (3.8, 0.387, 1.65844),
        (-7.744, 0.178, None),
        (-2.469, 0.107, 1.80518),
        (-11.113, 0.016, None),
        (2.817, 0.301, 1.58913),  # 20
        (43.421, 1.398, None),
        (4.926, 0.086, 1.80518),
        (1.793, 0.132, None),
        (5.745, 0.333, 1.51633),
        (-2.317, 0.016, None),  # 25
        (2.1, 0.311, 1.51633),
        (-12.874, 0.43, None),
        (INF, 0.591, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770510A/example-4")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
