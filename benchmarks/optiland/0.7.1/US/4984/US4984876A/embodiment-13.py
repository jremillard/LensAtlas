"""Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.65 to 1.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (11.726, 2.6, 0.008203913),
    2: (6.18, 7.304, 0.008384232),
    3: (1.0, 9.574, 0.008592794),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.886, 1.2, 1.80518),  # 1
        (16.437, 1.55, None),
        (20.247, 3.8, 1.6968),
        (-81.416, d4, None),
        (-47.194, 0.9, 1.6968),  # 5
        (7.676, 1.4, None),
        (8.472, 2.5, 1.80518),
        (11.395, d8, None),
        (INF, 1.6, None),
        (-42.162, 2.2, 1.7725),  # 10
        (-13.321, 0.1, None),
        (8.173, 2.8, 1.7725),
        (-78.403, 0.6, None),
        (-23.791, 3.4, 1.80518),
        (6.337, 2.1, None),  # 15
        (14.63, 3.1, 1.78831),
        (-15.984, 1.5, None),
        (INF, 8.5, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-13")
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
