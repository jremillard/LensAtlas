"""Zoom lens, 7 elements, 36 to 77.6 mm, f/4.1 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (24.3228, 42.9869),
    2: (12.0723, 53.875),
    3: (0.8687, 75.3392),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (49.349, 1.6, 1.84042),  # 1
        (18.462, 6.0, None),
        (-225.999, 1.5, 1.79631),
        (52.055, 1.3, None),
        (31.34, 3.8, 1.79504),  # 5
        (264.001, d6, None),
        (INF, 0.0, None),
        (24.089, 3.3, 1.6228),
        (-91.328, 1.1, None),
        (18.442, 3.8, 1.58913),  # 10
        (136.206, 0.7, None),
        (-77.482, 4.2, 1.80384),
        (14.876, 3.8, None),
        (362.115, 2.0, 1.51823),
        (-26.778, 3.0, None),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539581A/example-6")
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
