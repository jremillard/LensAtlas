"""Zoom lens, 9 elements, 28.8 to 81.6 mm, f/3.5 to 8.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (15.45, 12.4, 7.597257),
    2: (8.95, 3.9, 30.92904),
    3: (1.0, 2.4, 50.58028),
}


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-90.43, 1.5, 1.7725),  # 1
        (18.05, 1.93, None),
        (20.71, 5.55, 1.68893),
        (182.502, d4, None),
        (26.29, 3.33, 1.51633),  # 5
        (-92.39, 0.15, None),
        (18.73, 2.97, 1.62299),
        (-371.8, 0.59, None),
        (-40.09, 5.0, 1.84666),
        (18.27, 0.5, None),  # 10
        (39.9, 2.98, 1.69895),
        (-22.96, 1.0, None),
        (INF, d13, None),
        (-130.84, 4.9, 1.64769),
        (-17.58, 1.56, None),  # 15
        (-15.45, 1.2, 1.71299),
        (-33.88, 1.49, None),
        (-21.19, 1.4, 1.7725),
        (203.49, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5289317A/example-22")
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
