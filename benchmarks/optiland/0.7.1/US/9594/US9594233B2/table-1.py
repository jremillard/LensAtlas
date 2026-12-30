"""Zoom lens, 5 elements, 21.92 to 24.064 mm, f/2.413 to 2.526. Optiland 0.7.1.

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
    1: (38.793, 21.71144),
    2: (33.214, 22.9179),
}


def rows(d2, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (1168.0, 1.73, 1.516),  # 1
        (24.9, d2, None),
        (50.1, 5.99, 1.603),
        (-50.1, 0.92, None),
        (17.7, 10.18, 1.667),  # 5
        (92.5, 1.13, None),
        (-40.9, 2.95, 1.785),
        (14.6, 1.14, None),
        (99.2, 5.7, 1.639),
        (-17.7, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9594233B2/table-1")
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
