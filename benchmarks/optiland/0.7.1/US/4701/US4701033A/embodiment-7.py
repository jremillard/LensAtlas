"""Zoom lens, 9 elements, 39 to 62 mm, f/3.5 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d14, d16
    1: (2.0, 6.127, 13.171, 11.831065),
    2: (17.929, 1.627, 3.028, 26.474933),
}


def rows(d5, d8, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (72.723, 1.5, 1.84666),  # 1
        (36.11, 3.3, 1.7545),
        (99.738, 0.15, None),
        (20.577, 3.2, 1.6968),
        (33.202, d5, None),  # 5
        (-72.949, 1.1, 1.6968),
        (26.059, 1.7, 1.84666),
        (90.879, d8, None),
        (27.153, 2.2, 1.7725),
        (-29.043, 0.55, None),  # 10
        (-16.039, 0.8, 1.75),
        (28.462, 2.373, None),
        (94.968, 3.78, 1.8075),
        (-18.147, d14, None),
        (-28.33, 1.8, 1.7725),  # 15
        (-1952.438, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4701033A/embodiment-7")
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
