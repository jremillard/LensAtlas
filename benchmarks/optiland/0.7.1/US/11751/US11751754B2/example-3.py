"""Endoscope objective, 10 elements, 1.18 to 1.35 mm, f/4.668 to 5.144. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.059  # no value depends on it

POSITIONS = {  # d8, d12
    1: (1.89287, 0.2525),
    2: (0.3152, 1.83017),
}


def rows(d8, d12):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.3681, 1.883),  # 1
        (1.2615, 1.2912, None),
        (-2.2203, 0.3205, 1.883),
        (2.4126, 1.0395, 1.80518),
        (-2.894, 1.5151, None),  # 5
        (-5.9112, 0.6278, 1.51633),
        (-2.6222, 0.3366, 1.883),
        (-2.7053, d8, None),
        (INF, 0.0, None),
        (2.6146, 0.4196, 1.48749),  # 10
        (-3.4652, 0.3366, 1.74077),
        (433.6892, d12, None),
        (12.354, 0.3366, 1.48749),
        (2.0603, 0.2092, None),
        (3.0328, 0.9456, 1.51742),  # 15
        (-2.7662, 0.3366, 1.95906),
        (-3.592, 1.0222, None),
        (INF, 6.2581, 1.51633),
        (INF, 0.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11751754B2/example-3")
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
print(json.dumps(out))
