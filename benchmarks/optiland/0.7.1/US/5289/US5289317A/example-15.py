"""Zoom lens, 10 elements, 36.19 to 130.51 mm, f/3.6 to 8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (24.22, 12.19, 11.04051),
    2: (9.65, 3.24, 42.87406),
    3: (0.98, 0.48, 79.97633),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-87.6, 1.75, 1.7725),  # 1
        (26.42, 2.35, None),
        (28.26, 5.33, 1.58347),
        (-2878.99, d4, None),
        (40.19, 2.73, 1.51633),  # 5
        (-160.34, 0.2, None),
        (29.79, 4.68, 1.57135),
        (-27.74, 1.19, 1.84666),
        (-737.02, 7.54, None),
        (INF, 1.15, None),  # 10
        (77.19, 1.33, 1.834),
        (24.48, 0.67, None),
        (41.72, 2.55, 1.68893),
        (-49.37, d14, None),
        (38.93, 3.5, 1.59551),  # 15
        (-42.87, 0.19, None),
        (185.98, 1.3, 1.834),
        (27.46, 5.62, None),
        (-14.34, 1.5, 1.62299),
        (-61.83, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5289317A/example-15")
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
