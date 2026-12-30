"""Projection zoom lens, 24 to 31 mm, f/1.7. Optiland 0.7.1.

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
    1: (3.8331, 11.0122, 2.2131, 1.27, 12.949),
    2: (2.939, 0.4289, 8.831, 3.0896, 13.375),
}


def rows(d8, d10, d16, d25, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (54.634, 6.5, 1.8042),  # 1
        (179.057, 0.2, None),
        (36.987, 1.6, 1.7725),
        (22.631, 7.7, None),
        (204.301, 1.5, 1.60311),  # 5
        (24.083, 10.0, None),
        (-39.931, 1.4, 1.497),
        (65.204, d8, None),
        (304.48, 5.0, 1.8042),
        (-70.059, d10, None),  # 10
        (41.848, 8.4, 1.62004),
        (-34.535, 1.0, 1.78472),
        (-73.405, 18.4, None),
        (61.881, 5.0, 1.497),
        (-26.154, 1.0, 1.64),  # 15
        (-42.908, d16, None),
        (-136.915, 2.0, 1.71736),
        (46.267, 5.6, None),
        (-18.475, 1.0, 1.7552),
        (67.041, 8.1, 1.60311),  # 20
        (-26.352, 0.2, None),
        (-229.169, 5.4, 1.7725),
        (-49.786, 0.2, None),
        (65.567, 4.4, 1.60311),
        (INF, d25, None),  # 25
        (50.265, 5.5, 1.78472),
        (252.444, 0.8, None),
        (INF, 25.0, 1.58913),
        (INF, 3.0, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7173766B2/example-8")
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
