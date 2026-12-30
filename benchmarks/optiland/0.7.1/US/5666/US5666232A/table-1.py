"""Zoom lens, 7 elements, 142.79 to 196 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d15
    1: (40.0, 3.0, 150.34944),
    2: (18.53, 11.89, 150.350248),
    3: (0.21, 22.3, 150.355508),
}


def rows(d4, d10, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-335.45, 3.0, 1.75582),  # 1
        (90.985, 9.07, None),
        (103.395, 6.97, 1.805),
        (228.134, d4, None),
        (88.869, 12.0, 1.805),  # 5
        (662.978, 13.26, None),
        (91.45, 2.64, 1.805),
        (33.386, 0.2, None),
        (33.513, 12.0, 1.62372),
        (-690.075, d10, None),  # 10
        (INF, 13.28, None),
        (-57.373, 1.8, 1.49116),
        (136.409, 3.25, None),
        (-130.991, 12.0, 1.805),
        (-55.681, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666232A/table-1")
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
