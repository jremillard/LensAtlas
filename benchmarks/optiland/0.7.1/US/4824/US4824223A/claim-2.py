"""Zoom projection lens, 70 to 120 mm F/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d14
    1: (51.0, 0.7, 57.8559),
    2: (2.139, 49.561, 54.1352),
}


def rows(d2, d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-141.25, 2.0, 1.487),  # 1
        (262.27, d2, None),
        (53.858, 3.5, 1.713),
        (205.35, 7.0, None),
        (57.876, 9.6, 1.805),  # 5
        (32.313, 1.105, None),
        (45.643, 3.2, 1.713),
        (117.15, d8, None),
        (22.582, 7.6, 1.744),
        (34.227, 1.837, None),  # 10
        (-658.79, 1.2, 1.773),
        (26.799, 6.4, None),
        (81.752, 3.5, 1.744),
        (-81.752, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4824223A/claim-2")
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
