"""Zoom lens, 10 elements, 36.22 to 101.85 mm, f/2.9 to 6.8. Optiland 0.7.1.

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
    1: (19.34, 8.49, 11.35585),
    2: (9.26, 2.98, 33.10275),
    3: (0.89, 0.86, 59.58138),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-72.15, 1.7, 1.6968),  # 1
        (24.07, 2.44, None),
        (28.01, 4.1, 1.68893),
        (166.66, d4, None),
        (46.03, 3.25, 1.48749),  # 5
        (-53.87, 0.2, None),
        (22.75, 5.97, 1.58267),
        (-22.75, 1.98, 1.84666),
        (93.76, 1.48, None),
        (INF, 3.1, None),  # 10
        (45.81, 1.23, 1.834),
        (22.25, 1.13, None),
        (60.32, 3.5, 1.68893),
        (-31.53, d14, None),
        (283.83, 3.69, 1.62004),  # 15
        (-24.21, 2.33, None),
        (-20.32, 1.2, 1.744),
        (68.93, 4.47, None),
        (-18.45, 1.5, 1.62299),
        (-31.43, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5289317A/example-9")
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
