"""Zoom lens, 12 elements, 6.13 to 23.04 mm, f/3 to 2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.31  # no value depends on it

POSITIONS = {  # d6, d12, d16, d20, d23
    1: (0.54, 9.3, 1.03, 9.6, 8.030285),
    2: (3.86, 4.8, 5.53, 5.1, 7.999615),
    3: (16.17, 0.3, 10.03, 0.6, 7.979732),
}


def rows(d6, d12, d16, d20, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (12.94, 0.72, 1.7725),  # 1
        (7.65, 2.04, None),
        (-30.38, 0.72, 1.7725),
        (16.88, 0.12, None),
        (11.83, 1.44, 1.80518),  # 5
        (20.68, d6, None),
        (22.37, 0.72, 1.80518),
        (10.08, 0.06, None),
        (10.52, 2.76, 1.6968),
        (-14.9, 0.06, None),  # 10
        (9.98, 1.44, 1.6968),
        (19.93, d12, None),
        (INF, 0.6, None),
        (-15.97, 1.2, 1.78472),
        (-8.87, 0.72, 1.60311),  # 15
        (12.82, d16, None),
        (18.7, 0.72, 1.80518),
        (7.37, 0.12, None),
        (7.84, 2.16, 1.58913),
        (-17.3, d20, None),  # 20
        (20.49, 2.16, 1.65844),
        (-7.57, 0.72, 1.56732),
        (99.35, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5229886A/example-3")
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
