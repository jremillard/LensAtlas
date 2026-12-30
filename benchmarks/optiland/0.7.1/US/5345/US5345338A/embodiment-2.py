"""Zoom lens of a copying machine, 185 to 209.2 mm, 0.5 to 2 times, 5 lenses. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d9, d11
    1: (21.12, 6.37, 5.86, 260.34),
    2: (5.89, 5.49, 2.64, 327.01),
    3: (1.0, 5.2, 1.6, 398.19),
    4: (2.52, 5.09, 6.26, 463.61),
    5: (7.36, 4.76, 21.11, 512.61),
}


def rows(d2, d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-172.29, 3.8, 1.5168),  # 1
        (INF, d2, None),
        (47.4, 8.3, 1.691),
        (223.75, d4, None),
        (-135.51, 3.7, 1.6259),  # 5
        (44.08, 5.0, None),
        (INF, 0.5, None),
        (83.42, 4.9, 1.7725),
        (-102.52, d9, None),
        (200.23, 3.6, 1.5168),  # 10
        (88.47, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5345338A/embodiment-2")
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
