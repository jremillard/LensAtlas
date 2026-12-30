"""Zoom lens, 15 elements, 10.44 to 57.57 mm, f/1.2 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.52  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d28
    1: (1.55, 22.841, 17.102, 4.485, 5.925917),
    2: (21.27, 3.121, 2.844, 18.743, 5.929338),
}


def rows(d5, d10, d11, d16, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (172.71, 2.25, 1.80518),  # 1
        (43.6, 8.8, 1.60311),
        (-85.13, 0.15, None),
        (30.91, 3.8, 1.62299),
        (65.49, d5, None),  # 5
        (203.42, 1.2, 1.6968),
        (18.28, 4.3, None),
        (-22.25, 1.05, 1.6968),
        (22.26, 3.2, 1.84666),
        (175.74, d10, None),  # 10
        (INF, d11, None),
        (4913.99, 3.3, 1.7495),
        (-34.63, 0.15, None),
        (37.25, 6.2, 1.62299),
        (-24.96, 1.18, 1.84666),  # 15
        (-61.95, d16, None),
        (-21.24, 1.2, 1.5927),
        (-480.1, 8.2, None),
        (-449.16, 4.55, 1.713),
        (-26.86, 0.15, None),  # 20
        (47.81, 1.3, 1.84666),
        (19.77, 2.9, None),
        (68.25, 4.2, 1.60311),
        (-42.6, 0.15, None),
        (22.85, 4.2, 1.51633),  # 25
        (360.36, 5.0, None),
        (INF, 5.0, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4763998A/example-8")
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
print(json.dumps(out))
