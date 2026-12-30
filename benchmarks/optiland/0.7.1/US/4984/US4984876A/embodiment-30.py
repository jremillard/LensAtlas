"""Zoom lens, 9 elements, 22 to 9.2 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d20
    1: (12.873, 1.8, 2.089335),
    2: (6.965, 9.579, 2.089738),
    3: (1.0, 12.864, 2.089751),
}


def rows(d4, d9, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (31.58, 1.4, 1.84666),  # 1
        (17.516, 1.35, None),
        (19.812, 6.0, 1.7725),
        (-95.136, d4, None),
        (30.621, 1.0, 1.7725),  # 5
        (11.301, 2.3, None),
        (-15.719, 1.0, 1.713),
        (13.92, 2.5, 1.80518),
        (-192.32, d9, None),
        (INF, 1.5, None),  # 10
        (9.797, 3.2, 1.7725),
        (-55.688, 2.2, None),
        (-12.39, 2.2, 1.84666),
        (11.506, 1.1, None),
        (67.549, 3.1, 1.7425),  # 15
        (-12.763, 0.1, None),
        (13.089, 3.5, 1.7425),
        (-210.947, 3.0, None),
        (INF, 8.5, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-30")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
