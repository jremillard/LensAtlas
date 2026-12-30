"""Endoscope objective, 10 elements, 1 to 0.999 mm, f/3.755 to 3.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d11
    1: (0.48991, 3.25356),
    2: (1.03205, 2.71142),
}


def rows(d8, d11):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (INF, 0.6321, 1.883),  # 1
        (1.8812, 0.6957, None),
        (INF, 0.0158, None),
        (INF, 0.9482, 1.521),
        (INF, 0.3161, None),  # 5
        (-5.3755, 0.4741, 1.883),
        (3.2188, 0.7902, 1.58144),
        (-32.1823, d8, None),
        (3.9802, 1.1062, 1.58267),
        (-2.0251, 0.6321, 1.816),  # 10
        (-54.4755, d11, None),
        (INF, 0.158, None),
        (11.0632, 0.4741, 1.883),
        (1.7988, 0.9482, 1.80518),
        (6.186, 0.079, None),  # 15
        (2.7854, 1.2643, 1.58144),
        (-4.4702, 0.1264, None),
        (3.3806, 1.2643, 1.51823),
        (-1.8964, 0.4741, 1.92286),
        (-20.5234, 0.7428, None),  # 20
        (INF, 0.0474, None),
        (INF, 0.0522, 1.53),
        (INF, 5.7019, 1.72916),
        (INF, 0.0158, 1.51),
        (INF, 0.7902, 1.6135),  # 25
        (INF, 0.3161, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9459443B2/example-1")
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
