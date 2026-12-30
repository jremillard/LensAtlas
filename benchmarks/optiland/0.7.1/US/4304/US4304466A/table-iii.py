"""Zoom lens, 10 elements, 76.5 to 192 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d19
    1: (44.107, 37.01416),
    2: (15.649, 67.11507),
    3: (2.1, 103.6945),
}


def rows(d4, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-88.1, 2.5, 1.642),  # 1
        (67.104, 0.19, None),
        (64.014, 4.5, 1.812),
        (136.313, d4, None),
        (134.983, 6.5, 1.609),  # 5
        (-159.956, 0.15, None),
        (58.708, 12.5, 1.489),
        (-98.315, 2.0, 1.812),
        (573.019, 0.15, None),
        (28.413, 15.4, 1.489),  # 10
        (335.947, 3.2, 1.646),
        (25.535, 2.95, None),
        (35.799, 5.74, 1.489),
        (110.481, 6.02, None),
        (INF, 15.8, None),  # 15
        (-20.282, 2.33, 1.605),
        (-40.78, 0.2, None),
        (142.976, 3.76, 1.791),
        (-296.675, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4304466A/table-iii")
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
out["f_front"] = None  # this program cannot calculate it
print(json.dumps(out))
