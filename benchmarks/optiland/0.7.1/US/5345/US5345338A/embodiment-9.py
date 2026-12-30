"""Zoom lens of a copying machine, 194 to 220 mm, 0.5 to 2 times, 4 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d9
    1: (5.01, 19.4, 233.21),
    2: (4.24, 6.54, 324.12),
    3: (4.0, 2.5, 406.63),
    4: (3.85, 7.39, 474.56),
    5: (3.38, 23.05, 522.84),
}


def rows(d2, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (46.71, 11.0, 1.717),  # 1
        (147.33, d2, None),
        (-280.0, 2.5, 1.6398),
        (43.23, 7.0, None),
        (INF, 8.65, None),  # 5
        (105.5, 6.5, 1.6968),
        (-113.29, d7, None),
        (280.0, 3.5, 1.5168),
        (88.03, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5345338A/embodiment-9")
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
