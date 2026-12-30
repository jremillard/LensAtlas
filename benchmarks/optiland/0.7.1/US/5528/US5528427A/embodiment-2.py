"""Zoom lens, 15 elements, 29 to 132.58 mm, f/4 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d28
    1: (1.23, 18.16, 1.37, 8.6, 38.29435),
    2: (21.38, 8.22, 5.76, 4.22, 46.41919),
    3: (33.23, 1.85, 8.11, 1.87, 50.74086),
}


def rows(d5, d13, d19, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (128.622, 2.0, 1.84666),  # 1
        (59.168, 6.4, 1.6516),
        (6013.165, 0.1, None),
        (42.33, 5.0, 1.6968),
        (100.826, d5, None),  # 5
        (58.583, 1.2, 1.834),
        (12.947, 6.0, None),
        (-78.767, 1.1, 1.804),
        (52.766, 0.1, None),
        (21.318, 4.2, 1.84666),  # 10
        (-52.841, 1.1, None),
        (-31.884, 1.1, 1.83481),
        (51.054, d13, None),
        (INF, 0.0, None),
        (25.604, 1.2, 1.84666),  # 15
        (13.831, 5.6, 1.60311),
        (-33.304, 0.12, None),
        (25.084, 2.2, 1.6968),
        (53.196, d19, None),
        (-72.832, 3.18, 1.7552),  # 20
        (-13.495, 1.1, 1.804),
        (63.626, d22, None),
        (102.1, 5.46, 1.48749),
        (-17.528, 0.12, None),
        (66.393, 3.01, 1.60311),  # 25
        (349.091, 2.9, None),
        (-15.781, 1.39, 1.84666),
        (-33.988, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5528427A/embodiment-2")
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
