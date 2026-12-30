"""Zoom projection lens, 15 elements, focal length 1 to 1.49, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d16, d18, d33
    1: (0.2217, 1.9763, 0.1971, 0.3679, -0.0001091969),
    2: (0.8851, 1.422, 0.2693, 0.1865, -9.68036e-05),
    3: (1.2881, 1.0495, 0.2876, 0.1378, -0.0001028316),
}


def rows(d6, d12, d16, d18, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (9.5756, 0.1479, 1.80518),  # 1
        (3.8294, 0.6755, None),
        (12.7237, 0.3868, 1.51633),
        (-40.4661, 0.0099, None),
        (3.5349, 0.733, 1.713),  # 5
        (-181.2686, d6, None),
        (3.3393, 0.0936, 1.497),
        (1.4274, 0.5457, None),
        (-7.5781, 0.0838, 1.497),
        (1.3799, 0.201, None),  # 10
        (1.4489, 0.2412, 1.804),
        (2.2745, d12, None),
        (-1.8532, 0.0559, 1.7725),
        (1.8532, 0.1969, None),
        (3.2894, 0.1584, 1.80518),  # 15
        (-3.2894, d16, None),
        (16.0738, 0.1271, 1.5168),
        (-4.8045, d18, None),
        (INF, 1.1548, None),
        (-16.9852, 0.0953, 1.83481),  # 20
        (2.9268, 0.0815, None),
        (3.7685, 0.2815, 1.497),
        (-2.5788, 0.0099, None),
        (6.1265, 0.3556, 1.497),
        (-1.6502, 0.1027, None),  # 25
        (-1.6337, 0.0789, 1.64769),
        (-15.483, 0.0099, None),
        (8.8299, 0.2531, 1.497),
        (-3.5314, 0.0099, None),
        (3.9468, 0.2665, 1.497),  # 30
        (-5.0928, 0.6861, None),
        (INF, 2.95, 1.51633),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7672062B2/example-5")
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
