"""Zoom lens, 12 elements, 102 to 292.83 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d16, d21
    1: (4.31, 23.68, 2.65, 25.98, 38.64583),
    2: (28.81, 12.36, 13.97, 17.38, 47.22418),
    3: (54.31, 5.35, 20.98, 1.18, 63.40264),
}


def rows(d5, d9, d13, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (87.2, 7.0, 1.48749),  # 1
        (-514.49, 0.2, None),
        (95.55, 6.0, 1.48749),
        (-259.79, 2.0, 1.80518),
        (521.41, d5, None),  # 5
        (-56.22, 1.6, 1.7725),
        (30.41, 2.83, None),
        (37.12, 4.5, 1.65896),
        (-134.48, d9, None),
        (-679.31, 1.5, 1.84666),  # 10
        (82.83, 2.6, None),
        (81.94, 5.6, 1.53215),
        (-35.32, d13, None),
        (45.93, 6.0, 1.51263),
        (-30.97, 1.4, 1.834),  # 15
        (-67.2, d16, None),
        (-154.25, 1.2, 1.883),
        (38.68, 1.7, None),
        (-692.12, 3.0, 1.76182),
        (-23.73, 1.1, 1.7725),  # 20
        (800.0, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5042927A/example-5")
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
