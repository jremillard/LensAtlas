"""Zoom lens, 9 elements, 9.263 to 26.218 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d27
    1: (0.6, 0.93, 13.76, 0.06831),
    2: (7.25, 1.47, 6.57, 0.146505),
    3: (13.19, 0.8, 1.3, 0.152069),
}


def rows(d4, d8, d10, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (20.625, 1.5, 1.84666),  # 1
        (15.82, 0.43, None),
        (17.493, 4.8, 1.6968),
        (INF, d4, None),
        (119.748, 0.9, 1.6968),  # 5
        (8.057, 2.4, None),
        (-21.012, 0.9, 1.6968),
        (25.927, d8, None),
        (17.35, 2.0, 1.84666),
        (INF, d10, None),  # 10
        (INF, 1.5, None),
        (10.772, 4.6, 1.7495),
        (-16.544, 0.21, None),
        (-11.348, 1.0, 1.84666),
        (11.348, 2.62, None),  # 15
        (43.09, 3.2, 1.6968),
        (-12.182, 0.15, None),
        (43.592, 2.2, 1.6968),
        (-56.152, 4.95, None),
        (INF, 7.9, 1.51633),  # 20
        (INF, 1.2, 1.51633),
        (INF, 5.1, 1.54771),
        (INF, 0.9, None),
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),  # 25
        (INF, 0.6, 1.48749),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5168402A/embodiment-1")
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
