"""Zoom lens, 14 elements, 100 to 300 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d23
    1: (5.4233, 38.7633, 27.2117, 82.107175),
    2: (47.4233, 19.7157, 4.2593, 82.107145),
    3: (61.4233, 0.6681, 9.3069, 82.107118),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (140.38353, 3.0, 1.80518),  # 1
        (79.09396, 7.0, 1.58913),
        (1630.32675, 0.2, None),
        (110.2491, 5.0, 1.51633),
        (116312.0, d5, None),  # 5
        (-428.7785, 1.5, 1.6968),
        (51.9271, 3.33372, None),
        (-60.71653, 1.5, 1.6968),
        (45.23708, 3.59112, 1.80518),
        (2035.53924, d10, None),  # 10
        (117.04914, 5.46909, 1.53172),
        (-34.67804, 2.4, 1.80518),
        (-63.11608, d13, None),
        (36.80057, 4.0, 1.61375),
        (106.71529, 1.0, None),  # 15
        (65.7732, 2.5, 1.84666),
        (36.82575, 3.95989, 1.5927),
        (63.63947, 33.85736, None),
        (137.6326, 3.5, 1.60311),
        (-108.04972, 2.51287, None),  # 20
        (-30.19297, 1.5, 1.7725),
        (273.98035, 3.85319, 1.64769),
        (-65.66392, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4420226A/example-5")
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
