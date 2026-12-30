"""Reproduction lens, 6 elements, 88.7 mm, f/7.4 to 7.3. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d6, d7, d9, d11, d13
    1: (1.626, 1.932, 0.233, 0.233, 2.262, 1.071, 258.0896),
    2: (0.233, 2.73, 0.716, 0.716, 2.73, 0.233, 190.251),
    3: (1.071, 2.262, 0.233, 0.233, 1.932, 1.626, 122.4438),
}


def rows(d2, d4, d6, d7, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-29.152, 1.861, 1.72342),  # 1
        (-180.948, d2, None),
        (109.244, 5.107, 1.7432),
        (-27.385, d4, None),
        (-21.825, 4.472, 1.56732),  # 5
        (-37.428, d6, None),
        (INF, d7, None),
        (37.438, 4.472, 1.56732),
        (21.825, d9, None),
        (27.385, 5.107, 1.7432),  # 10
        (-109.244, d11, None),
        (180.948, 1.861, 1.72342),
        (29.152, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4997265A/embodiment-3")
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
