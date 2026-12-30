"""Endoscope objective, 10 elements, 1 to 1.002 mm, f/3.754 to 3.76. Optiland 0.7.1.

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
    1: (0.46642, 2.91113),
    2: (1.05683, 2.32071),
}


def rows(d8, d11):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (INF, 0.6018, 1.883),  # 1
        (1.7838, 0.6623, None),
        (INF, 0.015, None),
        (INF, 0.9027, 1.521),
        (INF, 0.3009, None),  # 5
        (-5.8632, 0.4514, 1.883),
        (3.0388, 0.7523, 1.58144),
        (-262.6157, d8, None),
        (3.4555, 1.0532, 1.58267),
        (-1.9593, 0.6018, 1.816),  # 10
        (188.3682, d11, None),
        (INF, 0.1505, None),
        (6.6902, 0.4514, 1.883),
        (1.7629, 0.9027, 1.80518),
        (4.8177, 0.0752, None),  # 15
        (2.6152, 1.2037, 1.58144),
        (-4.6255, 0.1204, None),
        (3.3881, 1.2037, 1.51823),
        (-1.8055, 0.4514, 1.92286),
        (-14.9878, 0.7064, None),  # 20
        (INF, 0.0451, None),
        (INF, 0.0497, 1.53),
        (INF, 5.4285, 1.72916),
        (INF, 0.015, 1.51),
        (INF, 0.7523, 1.61062),  # 25
        (INF, 0.3009, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9459443B2/example-2")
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
