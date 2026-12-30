"""Zoom lens, 11 elements, 8.24 to 23.28 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.6, 0.93, 13.732, 0.239669),
    2: (7.689, 2.138, 5.436, 0.239301),
    3: (13.162, 0.8, 1.3, 0.239612),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (73.2004, 1.6, 1.84666),  # 1
        (38.6631, 4.1, 1.60311),
        (-296.7193, 0.15, None),
        (25.2092, 3.6, 1.713),
        (96.0259, d5, None),  # 5
        (42.4751, 0.9, 1.834),
        (8.9245, 3.2, None),
        (-14.4872, 0.9, 1.6968),
        (13.1736, 2.1, 1.84666),
        (99.334, d10, None),  # 10
        (38.3565, 1.6, 1.84666),
        (-147.1026, d12, None),
        (INF, 1.5, None),
        (12.2431, 6.0144, 1.762),
        (-28.0696, 0.27, None),  # 15
        (-12.3996, 1.4455, 1.84666),
        (12.7019, 2.8178, None),
        (52.4534, 3.5, 1.6968),
        (-12.2285, 0.15, None),
        (30.2496, 2.5, 1.6968),  # 20
        (-43.465, 4.5, None),
        (INF, 7.9, 1.51633),
        (INF, 1.2, 1.51633),
        (INF, 5.1, 1.54771),
        (INF, 0.9, None),  # 25
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),
        (INF, 0.6, 1.48749),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4969721A/embodiment-7")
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
