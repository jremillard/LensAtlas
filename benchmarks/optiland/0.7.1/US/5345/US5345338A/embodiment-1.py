"""Zoom lens of a copying machine, 185.8 to 210 mm, 0.5 to 2 times, 5 lenses. Optiland 0.7.1.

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
    1: (19.16, 6.26, 4.78, 262.04),
    2: (5.43, 5.69, 1.92, 328.72),
    3: (1.0, 5.5, 1.0, 400.14),
    4: (2.37, 5.39, 4.77, 467.01),
    5: (6.63, 5.04, 16.5, 519.48),
}


def rows(d2, d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-142.8, 3.0, 1.5168),  # 1
        (-1002.54, d2, None),
        (47.69, 6.1, 1.72),
        (398.98, d4, None),
        (-152.08, 4.2, 1.6545),  # 5
        (42.71, 5.77, None),
        (INF, 0.5, None),
        (81.04, 5.0, 1.757),
        (-105.55, d9, None),
        (210.0, 3.0, 1.5168),  # 10
        (80.85, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5345338A/embodiment-1")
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
