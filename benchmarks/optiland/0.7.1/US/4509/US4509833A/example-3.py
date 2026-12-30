"""Zoom lens, 13 elements, 100 to 283.5 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d10, d20, d25
    1: (144.2, 5.09, 123.663526),
    2: (39.04, 18.61, 177.773301),
    3: (2.53, 31.3, 228.599945),
}


def rows(d10, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (495.87, 15.2, 1.60311),  # 1
        (-38187.12, 0.52, None),
        (249.74, 6.65, 1.804),
        (75.16, 30.53, None),
        (967.89, 15.67, 1.63636),  # 5
        (-208.45, 3.47, None),
        (-186.58, 4.86, 1.816),
        (316.15, 4.14, None),
        (124.36, 10.02, 1.80518),
        (230.15, d10, None),  # 10
        (138.09, 13.1, 1.7725),
        (1176.37, 7.43, None),
        (92.8, 12.45, 1.713),
        (274.72, 0.43, None),
        (85.39, 11.13, 1.60311),  # 15
        (177.61, 4.86, None),
        (2691.12, 8.77, 1.84666),
        (58.45, 10.33, None),
        (275.05, 11.35, 1.7495),
        (-153.55, d20, None),  # 20
        (-513.47, 6.56, 1.60342),
        (-129.83, 5.09, 1.79952),
        (199.9, 7.75, None),
        (219.88, 8.81, 1.6398),
        (-401.32, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4509833A/example-3")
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
