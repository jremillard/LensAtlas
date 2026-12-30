"""Reproduction lens, 6 elements, 169.15 mm, f/6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11, d13
    1: (3.98, 8.57, 9.774, 2.777, 486.2743),
    2: (0.5, 12.05, 12.05, 0.5, 355.3066),
    3: (2.777, 9.774, 8.57, 3.98, 227.5562),
}


def rows(d2, d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-63.853, 3.0, 1.56732),  # 1
        (-6774.222, d2, None),
        (173.988, 9.12, 1.7433),
        (-74.2, d4, None),
        (-49.126, 10.03, 1.78472),  # 5
        (-66.698, 0.3, None),
        (INF, 0.3, None),
        (66.698, 10.03, 1.78472),
        (49.126, d9, None),
        (74.2, 9.12, 1.7433),  # 10
        (-173.988, d11, None),
        (6774.222, 3.0, 1.56732),
        (63.853, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4997265A/embodiment-11")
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
