"""Zoom lens, 13 elements, 51.6 to 195.09 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d15, d22
    1: (1.541, 42.732, 3.0, 47.77742),
    2: (21.541, 25.023, 20.709, 47.777259),
    3: (37.32, 5.681, 40.055, 47.773678),
}


def rows(d5, d10, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (133.0513, 2.8, 1.80518),  # 1
        (59.5519, 6.3, 1.43387),
        (926.53642, 0.1, None),
        (63.89169, 5.6, 1.60562),
        (-1078.87057, d5, None),  # 5
        (607.48246, 4.0, 1.84666),
        (-45.99987, 1.5, 1.6968),
        (51.2521, 3.983, None),
        (-42.48356, 1.5, 1.7725),
        (172.62281, d10, None),  # 10
        (102.34454, 1.5, 1.84666),
        (43.29393, 6.0, 1.618),
        (-108.15183, 0.1, None),
        (197.30914, 4.0, 1.7725),
        (-97.89799, d15, None),  # 15
        (23.46285, 6.5, 1.6228),
        (-53.25571, 2.5, 1.7725),
        (23.871, 20.132, None),
        (-173.49776, 4.5, 1.61375),
        (-26.03247, 4.345, None),  # 20
        (-22.97578, 4.18, 1.7725),
        (-47.50335, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4571033A/example-2")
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
