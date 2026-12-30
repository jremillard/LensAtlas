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
    1: (4.516, 10.0224, 2.213, 1.27, 13.002),
    2: (2.939, 0.4289, 7.2455, 7.4146, 12.805),
}


def rows(d8, d10, d16, d25, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (53.89, 6.5, 1.8042),  # 1
        (172.046, 0.2, None),
        (37.911, 1.6, 1.7725),
        (22.443, 7.7, None),
        (191.381, 1.5, 1.60311),  # 5
        (25.247, 10.0, None),
        (-39.874, 1.4, 1.497),
        (79.792, d8, None),
        (188.618, 5.0, 1.835),
        (-80.838, d10, None),  # 10
        (51.905, 8.4, 1.64769),
        (-28.826, 1.0, 1.80518),
        (-70.278, 18.4, None),
        (60.515, 5.0, 1.4565),
        (-33.341, 1.0, 1.58913),  # 15
        (-40.018, d16, None),
        (-2321.494, 2.0, 1.71736),
        (39.883, 5.5, None),
        (-18.28, 1.0, 1.7552),
        (61.351, 8.1, 1.60311),  # 20
        (-27.55, 0.2, None),
        (-72.107, 5.4, 1.7725),
        (-37.134, 0.2, None),
        (57.457, 4.4, 1.60311),
        (INF, d25, None),  # 25
        (46.607, 5.5, 1.78472),
        (167.958, 0.8, None),
        (INF, 25.0, 1.58913),
        (INF, 3.0, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7173766B2/example-4")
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
