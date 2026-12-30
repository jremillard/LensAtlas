"""Endoscope objective with zoom, 6 elements, 1.14 to 1.53 mm, f/7.3 to 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.057  # no value depends on it

POSITIONS = {  # d9, d11, d20
    1: (0.15, 1.32311, 0.0596),
    2: (1.32311, 0.15, 0.0947),
}


def rows(d9, d11, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.26, 1.883),  # 1
        (0.7216, 0.4587, None),
        (INF, 0.4, 1.52287),
        (INF, 0.03, None),
        (INF, 0.62, 1.514),  # 5
        (INF, 0.04, None),
        (3.6037, 0.6175, 1.883),
        (-1.8142, 0.05, None),
        (INF, d9, None),
        (-8.7484, 0.2, 1.90135),  # 10
        (2.585, d11, None),
        (INF, 0.0, None),
        (3.6204, 0.6208, 1.883),
        (-3.7375, 0.05, None),
        (4.4029, 0.8061, 1.51633),  # 15
        (-1.6972, 0.2, 1.84666),
        (39.0105, 1.2038, None),
        (INF, 1.1, 1.51633),
        (INF, 0.8, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6252723B1/embodiment-10")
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
