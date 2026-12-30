"""Zoom lens, 5 elements, 21.353 to 24.138 mm, f/2.409 to 2.558. Optiland 0.7.1.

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

POSITIONS = {  # d2, d10
    1: (40.154, 21.56366),
    2: (32.95, 23.14876),
}


def rows(d2, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 1.8, 1.516),  # 1
        (24.9, d2, None),
        (50.1, 4.8, 1.603),
        (-50.1, 0.93, None),
        (17.7, 10.18, 1.667),  # 5
        (92.5, 1.13, None),
        (-40.9, 3.03, 1.785),
        (14.6, 1.07, None),
        (98.9, 5.77, 1.639),
        (-17.7, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9594233B2/table-4")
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
