"""Projection zoom lens, 24 to 31 mm, f/1.8, comparative example. Optiland 0.7.1.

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

POSITIONS = {  # d8, d10, d16, d25, d30
    1: (4.293, 9.56, 2.213, 1.31, 12.093),
    2: (2.859, 0.4289, 7.3351, 7.4278, 11.583),
}


def rows(d8, d10, d16, d25, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (73.987, 6.5, 1.8042),  # 1
        (332.503, 0.2, None),
        (38.76, 1.6, 1.7725),
        (23.517, 7.0, None),
        (216.726, 1.5, 1.60311),  # 5
        (27.66, 7.7, None),
        (-37.071, 1.4, 1.497),
        (55.411, d8, None),
        (103.9, 5.0, 1.835),
        (-85.168, d10, None),  # 10
        (48.456, 8.4, 1.64769),
        (-30.313, 1.0, 1.80518),
        (-73.216, 18.4, None),
        (45.117, 5.0, 1.4565),
        (-28.989, 1.0, 1.58913),  # 15
        (-41.277, d16, None),
        (-152.991, 2.2, 1.71736),
        (37.555, 5.5, None),
        (-17.294, 1.0, 1.7552),
        (52.037, 9.1, 1.60311),  # 20
        (-24.466, 0.2, None),
        (-4576.813, 5.5, 1.7725),
        (-60.737, 0.2, None),
        (66.106, 5.7, 1.60311),
        (1371.728, d25, None),  # 25
        (60.992, 6.1, 1.78472),
        (-615.667, 0.8, None),
        (INF, 25.0, 1.58913),
        (INF, 3.0, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7173766B2/comparative-example-1")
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
print(json.dumps(out))
