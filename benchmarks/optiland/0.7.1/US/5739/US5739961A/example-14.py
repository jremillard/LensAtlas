"""Zoom lens, 11 elements, 1 to 12.05 mm, f/1.85 to 2.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d23
    1: (0.16, 4.4, 1.98, 1.573717),
    2: (2.68, 1.88, 0.97, 2.583255),
    3: (4.36, 0.2, 1.27, 2.282895),
}


def rows(d5, d11, d16, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (12.67, 0.3, 1.84666),  # 1
        (5.347, 1.36, 1.51633),
        (-19.569, 0.04, None),
        (4.738, 0.7, 1.72),
        (17.689, d5, None),  # 5
        (12.908, 0.16, 1.7725),
        (1.174, 0.6, None),
        (-2.249, 0.14, 1.6968),
        (2.823, 0.06, None),
        (2.539, 0.45, 1.84666),  # 10
        (-29.012, d11, None),
        (INF, 0.3, None),
        (4.647, 0.61, 1.51742),
        (-3.964, 0.22, None),
        (-2.404, 0.2, 1.7725),  # 15
        (-3.176, d16, None),
        (4.592, 0.16, 1.84666),
        (2.128, 0.71, 1.51633),
        (-6.021, 0.03, None),
        (5.369, 0.51, 1.51633),  # 20
        (-15.987, 1.01, None),
        (INF, 1.01, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739961A/example-14")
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
