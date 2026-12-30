"""Zoom lens, 15 elements, 82.1 to 198.34 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d25
    1: (1.09, 14.28, 39.671147),
    2: (41.37, 7.99, 39.708123),
    3: (58.22, 1.64, 39.721329),
}


def rows(d3, d8, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (86.87, 2.6, 1.80518),  # 1
        (45.18, 9.3, 1.6393),
        (-366.55, d3, None),
        (-259.07, 1.45, 1.7725),
        (68.23, 2.35, None),  # 5
        (-49.04, 2.5, 1.7725),
        (26.78, 4.1, 1.84666),
        (154.59, d8, None),
        (765.88, 1.7, 1.64769),
        (33.84, 6.2, 1.58913),  # 10
        (-50.25, 1.5, None),
        (INF, 1.83, None),
        (46.0, 6.0, 1.51633),
        (-53.01, 1.0, 1.72047),
        (-630.24, 0.15, None),  # 15
        (41.11, 3.8, 1.51633),
        (279.98, 10.87, None),
        (19.88, 2.0, 1.68893),
        (16.78, 22.62, None),
        (129.31, 1.8, 1.84666),  # 20
        (-410.45, 1.8, 1.7725),
        (37.9, 23.36, None),
        (45.78, 4.3, 1.618),
        (747.87, 1.1, 1.7552),
        (152.87, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4650291A/example-5")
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
