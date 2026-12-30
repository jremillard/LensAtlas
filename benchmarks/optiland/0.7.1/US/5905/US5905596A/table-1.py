"""Telecentric projection lens for liquid crystal panels, f = 101.6 mm, F/3.86. Optiland 0.7.1.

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

POSITIONS = {  # d11, d15
    1: (56.297, 45.956),
    2: (56.932, 53.69),
    3: (58.45, 72.209),
}


def rows(d11, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (62.32, 3.5, 1.48749),  # 1
        (27.601, 21.235, None),
        (96.697, 3.5, 1.48749),
        (50.662, 12.571, None),
        (299.95, 5.287, 1.7725),  # 5
        (-93.375, 5.982, None),
        (-48.34, 9.53, 1.62041),
        (-29.832, 5.0, 1.80518),
        (-38.864, 0.5, None),
        (-453.73, 5.0, 1.7432),  # 10
        (-152.5, d11, None),
        (-422.09, 3.5, 1.84666),
        (96.759, 7.499, None),
        (-299.47, 6.242, 1.7432),
        (-95.095, d15, None),  # 15
        (156.79, 16.424, 1.62041),
        (-218.49, 9.25, None),
        (INF, 63.715, 1.51633),
        (INF, 10.63741, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5905596A/table-1")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
