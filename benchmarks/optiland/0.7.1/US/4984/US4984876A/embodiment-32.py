"""Zoom lens, 9 elements, 14.8 to 7.65 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.38  # no value depends on it

POSITIONS = {  # d4, d9, d20
    1: (9.818, 1.5, 0.647867),
    2: (5.954, 5.0, 0.647848),
    3: (1.0, 7.32, 0.647757),
}


def rows(d4, d9, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (24.331, 1.2, 1.84666),  # 1
        (16.131, 1.1, None),
        (19.104, 5.7, 1.7725),
        (-119.429, d4, None),
        (24.423, 0.9, 1.781),  # 5
        (8.241, 2.4, None),
        (-11.348, 0.9, 1.717),
        (16.762, 2.3, 1.8466),
        (-38.695, d9, None),
        (INF, 1.5, None),  # 10
        (9.009, 2.8, 1.7725),
        (-22.169, 1.9, None),
        (-8.124, 1.9, 1.84666),
        (12.121, 1.0, None),
        (-797.728, 3.3, 1.7425),  # 15
        (-9.076, 0.1, None),
        (12.014, 4.4, 1.7425),
        (-67.356, 2.0, None),
        (INF, 8.0, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-32")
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
