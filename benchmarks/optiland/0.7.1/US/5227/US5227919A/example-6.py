"""Projection zoom lens, 11 elements, 136.87 to 263.27 mm, f/4.3 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d14, d20
    1: (4.25, 29.16, 26.86, 175.9842),
    2: (25.19, 15.81, 11.73, 183.5047),
    3: (36.46, 2.97, 2.99, 193.8362),
}


def rows(d3, d8, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (84.279, 3.0, 1.85501),  # 1
        (45.082, 11.04, 1.70557),
        (8148.5, d3, None),
        (366.559, 2.2, 1.71615),
        (58.609, 5.12, None),  # 5
        (-88.197, 2.2, 1.69979),
        (46.55, 4.86, 1.85501),
        (171.651, d8, None),
        (142.71, 4.82, 1.69979),
        (-121.323, 0.2, None),  # 10
        (99.903, 2.81, 1.69979),
        (206.085, 3.68, None),
        (-77.544, 2.5, 1.79191),
        (-176.898, d14, None),
        (1136.558, 2.5, 1.85501),  # 15
        (130.224, 2.81, None),
        (587.439, 6.49, 1.69979),
        (-115.698, 0.2, None),
        (-455.15, 4.66, 1.69979),
        (-124.607, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5227919A/example-6")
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
