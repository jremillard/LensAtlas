"""Projector zoom lens f/1.3, 1.83 times zoom, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d4, d12
    1: (0.133, 2.182, 0.3983),
    2: (1.967, 0.348, 0.4137),
}


def rows(d2, d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (3.366, 0.19, 1.501),  # 1
        (25.552, d2, None),
        (-10.498, 0.089, 1.651),
        (2.393, d4, None),
        (1.445, 0.215, 1.603),  # 5
        (-4.427, 0.006, None),
        (0.712, 0.307, 1.603),
        (3.565, 0.114, None),
        (-5.063, 0.393, 1.847),
        (0.396, 0.185, None),  # 10
        (0.689, 0.209, 1.784),
        (-1.505, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4118108A/table-a-prime")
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
