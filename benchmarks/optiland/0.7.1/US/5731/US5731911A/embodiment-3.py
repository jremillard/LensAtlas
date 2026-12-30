"""Reproduction lens, 8 elements, 143 to 134.1 mm, f/10.9 to 10.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d16
    1: (2.0, 6.56, 40.0, 4.784116),
    2: (7.28, 6.39, 34.89, 4.861392),
}


def rows(d4, d7, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (18.97, 3.51, 1.6129),  # 1
        (-138.69, 1.85, 1.85),
        (20.99, 1.4, None),
        (INF, d4, None),
        (19.53, 5.78, 1.4875),  # 5
        (-31.27, 2.1, 1.8467),
        (-57.19, d7, None),
        (31.62, 5.99, 1.5927),
        (-16.13, 3.4, 1.85),
        (42.62, 22.97, None),  # 10
        (-15.11, 2.5, 1.6968),
        (-62.57, 7.54, None),
        (126.35, 6.99, 1.7006),
        (-98.37, d14, None),
        (INF, 3.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5731911A/embodiment-3")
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
