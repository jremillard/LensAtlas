"""Endoscope objective, 9 elements, 0.97 mm, f/3.6, two focus positions. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.049  # no value depends on it

POSITIONS = {  # d11, d15
    1: (0.27, 1.9),
    2: (1.87, 0.3),
}


def rows(d11, d15):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.3, 1.883),  # 1
        (0.942, 0.74, None),
        (INF, 0.35, 1.521),
        (INF, 0.17, None),
        (-4.022, 1.72, 1.58144),  # 5
        (-1.766, 0.26, None),
        (INF, 0.7, 1.53172),
        (-1.151, 0.26, 1.92286),
        (-1.825, 0.04, None),
        (INF, 0.03, None),  # 10
        (INF, d11, None),
        (INF, 0.22, 1.7725),
        (1.352, 0.48, 1.69895),
        (4.178, 0.09, None),
        (INF, d15, None),  # 15
        (4.753, 1.04, 1.816),
        (-4.04, 0.04, None),
        (3.956, 1.44, 1.48749),
        (-2.089, 0.3, 1.95906),
        (15.196, 1.73, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10845586B2/example-2")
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
