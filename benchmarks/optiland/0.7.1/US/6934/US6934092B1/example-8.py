"""Zoom lens, 8 elements, 1 to 2.93 mm, f/2.85 to 5.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d9, d17, d19
    1: (2.98, 1.63, 0.53, 0.337598),
    2: (0.87, 0.77, 1.25, 0.337559),
    3: (0.45, 0.18, 1.97, 0.33681),
}


def rows(d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (52.653, 0.4, 1.84666),  # 1
        (-15.662, 0.08, None),
        (7.326, 0.26, 1.772499),
        (1.845, 0.31, None),
        (3.025, 0.21, 1.693501),  # 5
        (1.319, 0.42, None),
        (1.521, 0.4, 1.625882),
        (2.364, d8, None),
        (INF, d9, None),
        (2.473, 0.48, 1.583126),  # 10
        (-4.671, 0.05, None),
        (1.189, 0.48, 1.658441),
        (2.602, 0.19, None),
        (-9.676, 0.26, 1.84666),
        (0.993, 0.15, None),  # 15
        (2.436, 0.4, 1.834),
        (-3.761, d17, None),
        (INF, 0.82, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6934092B1/example-8")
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
