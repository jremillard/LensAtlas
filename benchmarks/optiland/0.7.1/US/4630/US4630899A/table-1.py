"""Zoom lens, 12 elements, 72 to 145.14 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d14, d22
    1: (5.012, 29.575, 1.0, 82.278172),
    2: (20.568, 14.019, 16.556, 82.244846),
    3: (31.598, 2.989, 27.586, 82.232223),
}


def rows(d3, d8, d14, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (127.524, 9.0, 1.66672),  # 1
        (-66.109, 2.5, 1.7552),
        (-245.758, d3, None),
        (-136.158, 1.35, 1.60311),
        (60.767, 2.44, None),  # 5
        (-64.282, 1.35, 1.60311),
        (50.461, 3.5, 1.7552),
        (-5835.54, d8, None),
        (226.548, 3.47, 1.60311),
        (-68.358, 0.15, None),  # 10
        (62.124, 1.4, 1.7552),
        (29.935, 4.4, 1.60311),
        (338.354, 4.4, None),
        (INF, d14, None),
        (-48.874, 1.2, 1.53996),  # 15
        (23644.7, 0.15, None),
        (38.239, 3.31, 1.66755),
        (-1218.25, 5.74, None),
        (-134.584, 1.1, 1.6398),
        (35.217, 6.61, None),  # 20
        (239.927, 3.23, 1.6935),
        (-48.356, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4630899A/table-1")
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
