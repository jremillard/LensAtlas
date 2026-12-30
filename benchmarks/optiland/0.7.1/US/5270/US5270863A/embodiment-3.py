"""Zoom lens, 7 elements, 10 to 20 mm, f/4.5 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.5  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15
    1: (10.406, 5.278, 7.831, 1.15973),
    2: (5.318, 6.947, 11.25, 1.159375),
    3: (1.0, 5.278, 17.267, 1.159657),
}


def rows(d6, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (30.5293, 1.0, 1.7725),  # 1
        (7.1938, 3.1218, None),
        (-23.2691, 1.0, 1.6968),
        (-50.9141, 0.2, None),
        (10.6858, 1.9, 1.80518),  # 5
        (15.0281, d6, None),
        (16.1064, 1.6, 1.79952),
        (-22.7496, 0.2, None),
        (7.1814, 2.0113, 1.57309),
        (-14.0151, 3.2493, 1.80518),  # 10
        (5.1904, d11, None),
        (16.4793, 1.9, 1.49216),
        (-16.8958, d13, None),
        (INF, 0.6, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270863A/embodiment-3")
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
print(json.dumps(out))
