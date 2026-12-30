"""Zoom lens, 10 elements, 2.29 to 4.58 mm, f/1.46 to 1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.11  # no value depends on it

POSITIONS = {  # d8, d9, d19, d21
    1: (10.53, 4.27, 3.44, 0.00261281),
    2: (4.43, 2.89, 4.83, -0.007431968),
    3: (2.07, 1.5, 6.21, -0.005343904),
}


def rows(d8, d9, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (20.99, 1.19, 1.7725),  # 1
        (6.34, 1.56, None),
        (9.78, 1.07, 1.7725),
        (6.3, 2.41, None),
        (-24.2, 0.94, 1.71299),  # 5
        (9.23, 0.49, None),
        (9.5, 2.17, 1.84665),
        (123.23, d8, None),
        (INF, d9, None),
        (11.2, 1.84, 1.80609),  # 10
        (-47.35, 0.16, None),
        (8.2, 1.81, 1.62041),
        (171.9, 0.38, None),
        (-14.16, 1.6, 1.84665),
        (7.26, 0.39, None),  # 15
        (21.36, 1.78, 1.62041),
        (-10.03, 0.17, None),
        (15.61, 1.72, 1.69679),
        (-20.03, d19, None),
        (INF, 3.32, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809882B2/embodiment-1")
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
