"""Projection lens, 14 elements, focal length 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d10, d27
    1: (1.083, 0.633, -0.001364774),
    2: (1.078, 0.638, -0.001606766),
}


def rows(d8, d10, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (2.869, 0.563, 1.7725),  # 1
        (7.542, 0.032, None),
        (2.241, 0.146, 1.7725),
        (1.345, 0.379, None),
        (3.788, 0.109, 1.713),  # 5
        (1.314, 0.527, None),
        (-2.624, 0.092, 1.8467),
        (3.426, d8, None),
        (-46.96, 0.348, 1.7725),
        (-2.476, d10, None),  # 10
        (3.292, 0.084, 1.8052),
        (1.332, 0.392, 1.74),
        (INF, 0.644, None),
        (INF, 0.9, None),
        (INF, 0.264, 1.699),  # 15
        (-0.966, 0.085, 1.5638),
        (1.882, 0.079, None),
        (40.714, 0.37, 1.5163),
        (-0.777, 0.084, 1.8467),
        (-2.149, 0.58, None),  # 20
        (-71.865, 0.352, 1.497),
        (-1.677, 0.01, None),
        (3.327, 0.502, 1.603),
        (-1.81, 0.092, 1.7847),
        (-4.422, 0.524, None),  # 25
        (INF, 1.882, 1.5163),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7880973B2/example-1")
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
