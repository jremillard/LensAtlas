"""Zoom lens of a copying machine, 185.6 to 210 mm, 0.5 to 2 times, 4 lenses. Optiland 0.7.1.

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
    1: (4.76, 7.61, 12.63, 229.45),
    2: (4.18, 6.84, 3.8, 311.28),
    3: (4.0, 6.6, 1.0, 388.32),
    4: (4.0, 6.81, 4.21, 455.05),
    5: (4.0, 7.45, 14.34, 507.09),
}


def rows(d2, d5, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (46.49, 9.0, 1.765),  # 1
        (175.56, d2, None),
        (-301.82, 3.4, 1.6545),
        (40.6, 9.4, None),
        (INF, d5, None),  # 5
        (89.22, 6.0, 1.67),
        (-110.95, d7, None),
        (242.54, 3.0, 1.5168),
        (72.17, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5345338A/embodiment-6")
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
