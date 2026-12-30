"""Zoom lens, 7 elements, 36 to 77.6 mm, f/4.1 to 5.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14
    1: (25.7478, 48.3308),
    2: (12.7973, 59.8423),
    3: (0.9535, 82.536),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (48.75, 1.6, 1.79668),  # 1
        (18.57, 6.0, None),
        (-198.59, 1.5, 1.79668),
        (49.752, 1.8, None),
        (32.337, 3.5, 1.79504),  # 5
        (264.002, d6, None),
        (25.468, 3.1, 1.62041),
        (-95.801, 1.8, None),
        (18.85, 3.5, 1.58913),
        (317.323, 0.7, None),  # 10
        (-76.224, 3.7, 1.80384),
        (15.61, 5.9, None),
        (-436.925, 2.0, 1.62041),
        (-29.606, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539581A/example-5")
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
