"""Zoom lens of a copying machine, 185.7 to 210 mm, 0.5 to 2 times, 4 lenses. Optiland 0.7.1.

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

POSITIONS = {  # d2, d5, d7, d9
    1: (6.62, 4.0, 16.75, 231.16),
    2: (6.15, 3.39, 5.55, 315.53),
    3: (6.0, 3.2, 2.0, 393.45),
    4: (6.0, 3.42, 5.75, 459.56),
    5: (6.0, 4.11, 17.55, 509.85),
}


def rows(d2, d5, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (41.64, 5.8, 1.708),  # 1
        (105.47, d2, None),
        (-215.95, 2.6, 1.6129),
        (39.98, 7.3, None),
        (INF, d5, None),  # 5
        (86.43, 5.0, 1.6968),
        (-102.92, d7, None),
        (234.51, 3.0, 1.5173),
        (79.16, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5345338A/embodiment-5")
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
