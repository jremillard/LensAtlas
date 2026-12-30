"""Zoom lens, 12 elements, 103 to 290.11 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d14, d17, d22
    1: (3.27, 20.44, 2.55, 26.14, 40.902487),
    2: (28.28, 9.68, 13.32, 17.42, 49.616141),
    3: (54.31, 2.52, 20.47, 1.14, 65.951196),
}


def rows(d5, d9, d14, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (114.286, 2.0, 1.80518),  # 1
        (72.562, 7.6, 1.48749),
        (-207.072, 0.2, None),
        (56.591, 4.0, 1.48749),
        (105.0, d5, None),  # 5
        (-61.005, 1.3, 1.804),
        (31.734, 2.85, None),
        (39.83, 3.7, 1.72825),
        (-161.753, d9, None),
        (INF, 5.0, None),  # 10
        (-2008.834, 1.6, 1.84666),
        (80.15, 2.6, None),
        (80.211, 5.5, 1.52226),
        (-35.893, d14, None),
        (44.11, 6.2, 1.48749),  # 15
        (-32.668, 1.4, 1.834),
        (-67.966, d17, None),
        (-150.229, 1.0, 1.883),
        (37.471, 1.3, None),
        (-375.21, 3.0, 1.76182),  # 20
        (-21.869, 1.0, 1.7725),
        (-800.0, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5241421A/example-10")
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
