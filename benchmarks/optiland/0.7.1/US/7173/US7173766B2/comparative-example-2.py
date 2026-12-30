"""Projection zoom lens, 24 to 31 mm, f/1.8, comparative example. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d17, d26, d31
    1: (6.2601, 10.3603, 2.213, 1.31, 12.224),
    2: (2.859, 0.4289, 10.2669, 6.5895, 12.103),
}


def rows(d8, d10, d17, d26, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (70.057, 6.5, 1.8042),  # 1
        (262.785, 0.2, None),
        (42.319, 1.6, 1.7725),
        (23.943, 9.3, None),
        (-280.845, 1.5, 1.60311),  # 5
        (28.623, 7.7, None),
        (-59.999, 1.4, 1.497),
        (124.924, d8, None),
        (171.496, 5.0, 1.835),
        (-57.464, d10, None),  # 10
        (32.268, 8.4, 1.64769),
        (41.969, 17.5, None),
        (34.859, 4.8, 1.4565),
        (-52.047, 0.7, None),
        (-145.062, 3.7, 1.497),  # 15
        (-25.826, 1.0, 1.58913),
        (-121.754, d17, None),
        (46.146, 2.2, 1.71736),
        (25.405, 5.6, None),
        (-18.502, 1.0, 1.7552),  # 20
        (41.453, 9.1, 1.60311),
        (-31.914, 0.2, None),
        (-263.903, 5.5, 1.7725),
        (-43.67, 0.2, None),
        (51.494, 5.7, 1.60311),  # 25
        (211.276, d26, None),
        (83.49, 6.1, 1.78472),
        (-214.371, 0.8, None),
        (INF, 25.0, 1.58913),
        (INF, 3.0, 1.5168),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7173766B2/comparative-example-2")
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
