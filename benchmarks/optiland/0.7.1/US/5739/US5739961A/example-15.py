"""Zoom lens, 13 elements, 1 to 12.39 mm, f/1.85 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d20, d27
    1: (0.17, 4.62, 2.26, 0.9055905),
    2: (2.75, 2.04, 1.09, 2.075064),
    3: (4.47, 0.33, 1.83, 1.337687),
}


def rows(d7, d13, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-18.112, 0.26, 1.84666),  # 1
        (5.282, 1.58, 1.51742),
        (-12.525, 0.04, None),
        (14.996, 0.77, 1.60342),
        (-16.458, 0.04, None),  # 5
        (5.051, 0.9, 1.60342),
        (-126.345, d7, None),
        (6.555, 0.17, 1.7725),
        (1.101, 0.62, None),
        (-2.133, 0.15, 1.6968),  # 10
        (2.712, 0.07, None),
        (2.489, 0.43, 1.84666),
        (-20.147, d13, None),
        (INF, 0.33, None),
        (5.804, 0.65, 1.63854),  # 15
        (-6.142, 0.03, None),
        (3.68, 0.7, 1.56732),
        (-45.57, 0.34, None),
        (-4.691, 0.17, 1.69895),
        (6.231, d20, None),  # 20
        (3.769, 0.17, 1.84666),
        (1.9, 0.85, 1.51633),
        (-5.85, 0.03, None),
        (6.587, 0.54, 1.51633),
        (-9.411, 1.09, None),  # 25
        (INF, 1.09, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739961A/example-15")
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
