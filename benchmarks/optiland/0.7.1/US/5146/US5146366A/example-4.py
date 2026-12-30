"""Zoom lens, 13 elements, 1 to 5.7 mm, f/2 to 2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.16, 2.03, 0.17, 0.766407),
    2: (1.32, 0.62, 0.43, 0.760114),
    3: (1.94, 0.29, 0.14, 0.75128),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (12.764, 0.138, 1.80518),  # 1
        (3.393, 0.596, 1.62299),
        (-8.311, 0.027, None),
        (2.44, 0.374, 1.6968),
        (6.491, d5, None),  # 5
        (5.72, 0.111, 1.7725),
        (1.048, 0.27, None),
        (-1.299, 0.097, 1.7725),
        (1.3, 0.291, 1.80518),
        (-7.256, d10, None),  # 10
        (-2.399, 0.111, 1.6968),
        (-162.835, d12, None),
        (5.275, 0.319, 1.6968),
        (-2.249, 0.458, None),
        (INF, 0.305, None),  # 15
        (3.817, 0.319, 1.58913),
        (-7.49, 0.187, None),
        (-1.322, 0.111, 1.80518),
        (-2.19, 0.02, None),
        (1.575, 0.402, 1.51742),  # 20
        (-6.234, 0.361, None),
        (3.427, 0.111, 1.80518),
        (1.07, 0.101, None),
        (2.632, 0.347, 1.56732),
        (-2.152, 0.749, None),  # 25
        (INF, 0.638, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5146366A/example-4")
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
