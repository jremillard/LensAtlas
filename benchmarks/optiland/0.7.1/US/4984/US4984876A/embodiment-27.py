"""Zoom lens, 9 elements, 14.8 to 7.65 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.38  # no value depends on it

POSITIONS = {  # d4, d9, d10, d18, d20
    1: (8.218, 1.5, 1.5, 2.0, 1.860287),
    2: (4.501, 5.217, 1.804, 1.696, 1.86035),
    3: (0.8, 8.918, 2.253, 1.247, 1.860264),
}


def rows(d4, d9, d10, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (25.107, 1.2, 1.84666),  # 1
        (15.861, 1.1, None),
        (18.975, 4.8, 1.7725),
        (-101.514, d4, None),
        (21.211, 0.9, 1.781),  # 5
        (8.919, 2.4, None),
        (-13.384, 0.9, 1.72),
        (15.208, 2.0, 1.84666),
        (-190.19, d9, None),
        (INF, d10, None),  # 10
        (8.334, 2.9, 1.7725),
        (-33.264, 1.9, None),
        (-8.91, 1.9, 1.84666),
        (10.559, 1.0, None),
        (70.057, 3.3, 1.7425),  # 15
        (-9.925, 0.1, None),
        (12.062, 3.8, 1.7425),
        (-91.78, d18, None),
        (INF, 8.0, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-27")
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
