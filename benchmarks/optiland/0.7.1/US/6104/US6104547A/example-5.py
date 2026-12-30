"""Zoom lens, 11 elements, 1 to 3 mm, f/2.5 to 2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d21, d23
    1: (0.19, 2.73, 1.01, 0.19, 0.604807),
    2: (1.32, 1.6, 0.89, 0.3, 0.607838),
    3: (2.55, 0.38, 0.81, 0.38, 0.606459),
}


def rows(d5, d11, d14, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (13.671, 0.25, 1.846659),  # 1
        (6.21, 0.79, 1.67),
        (-45.835, 0.04, None),
        (4.315, 0.49, 1.740999),
        (10.011, d5, None),  # 5
        (13.857, 0.15, 1.7865),
        (1.574, 0.48, None),
        (-23.814, 0.13, 1.725999),
        (1.875, 0.21, None),
        (2.103, 0.4, 1.846659),  # 10
        (6.902, d11, None),
        (INF, 0.26, None),
        (13.555, 0.19, 1.799516),
        (-5.441, d14, None),
        (1.623, 0.47, 1.800999),  # 15
        (-1.349, 0.14, 1.846659),
        (1.433, 0.4, None),
        (9.869, 0.3, 1.754998),
        (-4.317, 0.04, None),
        (2.344, 0.38, 1.785896),  # 20
        (24.552, d21, None),
        (INF, 0.94, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6104547A/example-5")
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
