"""Zoom lens for a copying machine, 6 elements, 209.7 to 185.5 mm, f/7 to 6.4. Optiland 0.7.1.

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

POSITIONS = {  # d2, d11, d13
    1: (1.991, 4.245, 387.3281),
    2: (12.599, 16.391, 236.2858),
    3: (13.0, 16.0, 515.3853),
}


def rows(d2, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-86.91, 3.6, 1.5407),  # 1
        (-184.61, d2, None),
        (39.66, 7.0, 1.7495),
        (-287.93, 4.3, None),
        (-124.74, 2.2, 1.8052),  # 5
        (38.71, 3.5, None),
        (INF, 4.6, None),
        (-87.56, 3.5, 1.6398),
        (-59.75, 2.2, None),
        (86.9, 8.0, 1.7755),  # 10
        (-605.51, d11, None),
        (271.91, 3.5, 1.5407),
        (97.19, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600489A/embodiment-3")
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
