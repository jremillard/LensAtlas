"""Zoom lens, 12 elements, 8.68 to 27.19 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.43  # no value depends on it

POSITIONS = {  # d5, d10, d21, d23, d25
    1: (0.5, 14.68, 4.85, 2.5, 9.451149),
    2: (11.75, 3.42, 6.12, 1.23, 9.451888),
}


def rows(d5, d10, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (51.23, 1.3, 1.80518),  # 1
        (27.35, 5.5, 1.62299),
        (-861.72, 0.15, None),
        (22.68, 4.1, 1.6968),
        (84.5, d5, None),  # 5
        (21.79, 0.7, 1.7859),
        (7.72, 2.7, None),
        (-13.76, 0.6, 1.70154),
        (9.63, 2.9, 1.84666),
        (-167.82, d10, None),  # 10
        (-5.79, 0.65, 1.5927),
        (-9.55, 0.15, None),
        (-15.85, 1.8, 1.60311),
        (-10.38, 1.0, None),
        (INF, 1.5, None),  # 15
        (92.29, 2.7, 1.6223),
        (-20.46, 0.15, None),
        (14.68, 2.7, 1.51742),
        (-170.76, 0.68, None),
        (17.06, 0.7, 1.84666),  # 20
        (7.69, d21, None),
        (12.3, 2.7, 1.48749),
        (-19.16, d23, None),
        (INF, 5.5, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4859042A/example-10")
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
