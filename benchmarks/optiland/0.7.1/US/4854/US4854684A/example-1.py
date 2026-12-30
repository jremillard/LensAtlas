"""Zoom lens, 12 elements, 1 to 2.85 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d13, d25
    1: (0.21, 1.4, 0.25, 0.38, 0.5534904),
    2: (0.91, 0.71, 0.54, 0.09, 0.5502834),
    3: (1.33, 0.28, 0.25, 0.38, 0.5523833),
}


def rows(d5, d10, d11, d13, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (6.712, 0.13, 1.80518),  # 1
        (2.88, 0.63, 1.51633),
        (-9.387, 0.02, None),
        (2.578, 0.41, 1.63854),
        (21.693, d5, None),  # 5
        (-18.98, 0.11, 1.6968),
        (1.118, 0.25, None),
        (-1.467, 0.09, 1.49831),
        (1.467, 0.19, 1.84666),
        (5.221, d10, None),  # 10
        (INF, d11, None),
        (7.47, 0.18, 1.65844),
        (-3.255, d13, None),
        (1.437, 0.31, 1.65844),
        (-5.882, 0.03, None),  # 15
        (-2.948, 0.11, 1.7552),
        (3.417, 0.72, None),
        (7.464, 0.11, 1.80518),
        (1.629, 0.09, None),
        (3.466, 0.3, 1.60311),  # 20
        (-2.293, 0.02, None),
        (1.55, 0.33, 1.6968),
        (-22.108, 0.22, None),
        (INF, 0.59, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4854684A/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
