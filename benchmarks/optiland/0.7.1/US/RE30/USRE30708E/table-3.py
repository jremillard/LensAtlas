"""Telephoto lens with focusing by one inner group, 7 elements, 100 mm. Optiland 0.7.1.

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

POSITIONS = {  # d10, d14
    1: (2.25, 40.4835),
    2: (10.208, 32.5261),
}


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (66.6001, 3.625, 1.48749),  # 1
        (-33.1516, 2.089, None),
        (-28.6739, 1.25, 1.8061),
        (-316.5437, 0.125, None),
        (41.3109, 3.25, 1.48749),  # 5
        (-57.4105, 24.974, None),
        (12.8482, 0.875, 1.713),
        (22.5379, 0.125, None),
        (22.9059, 0.5, 1.5725),
        (10.4573, d10, None),  # 10
        (37.1996, 0.75, 1.7552),
        (96.1965, 0.125, None),
        (86.0176, 0.625, 1.713),
        (19.462, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("USRE30708E/table-3")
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
out["track_1"] = None  # this program cannot calculate it
out["track_2"] = None  # this program cannot calculate it
print(json.dumps(out))
