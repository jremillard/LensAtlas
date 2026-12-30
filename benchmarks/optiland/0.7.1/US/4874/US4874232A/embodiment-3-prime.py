"""Zoom lens, 6 elements, 6.441 to 9.956 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.32  # no value depends on it

POSITIONS = {  # d1, d3, d5, d7, d16
    1: (5.843, 0.405, 0.485, 1.353, 1.051),
    2: (5.741, 0.507, 0.949, 0.889, 1.05077),
    3: (5.843, 0.405, 1.514, 0.324, 1.05103),
}


def rows(d1, d3, d5, d7, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (3.6592, 1.2439, 1.51633),
        (10.2654, d3, None),
        (INF, 3.0216, 1.54869),
        (INF, d5, None),  # 5
        (-3.4923, 0.3241, 1.883),
        (6.8817, d7, None),
        (INF, 1.2156, 1.6968),
        (-4.0989, 0.081, None),
        (9.0555, 1.2966, 1.51633),  # 10
        (-16.2565, 0.081, None),
        (3.4822, 1.8233, 1.6968),
        (INF, 0.5673, 1.78472),
        (3.4631, 0.7253, None),
        (INF, 1.6207, 1.54869),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4874232A/embodiment-3-prime")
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
