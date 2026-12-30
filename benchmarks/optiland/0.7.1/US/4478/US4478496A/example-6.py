"""Tele zoom with fixed rear part, 103.8 to 194.63 mm, F/4.5, example 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (1.5, 11.64, 58.582583),
    2: (25.72, 5.91, 58.614252),
    3: (36.5, 1.13, 58.628801),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (108.23, 2.1, 1.80518),  # 1
        (60.41, 7.0, 1.60738),
        (-624.84, 0.15, None),
        (130.14, 3.5, 1.51633),
        (1632.82, d5, None),  # 5
        (-1080.17, 1.8, 1.6968),
        (43.47, 4.22, None),
        (-39.75, 1.8, 1.72916),
        (42.29, 4.0, 1.84666),
        (11821.1, d10, None),  # 10
        (402.41, 6.5, 1.62012),
        (-29.99, 1.7, 1.80518),
        (-47.62, 0.15, None),
        (54.33, 6.7, 1.60562),
        (-48.68, 1.8, 1.84666),  # 15
        (-258.34, 9.99, None),
        (INF, 44.93, None),
        (112.28, 3.8, 1.56883),
        (-116.32, 15.42, None),
        (-37.29, 2.5, 1.61272),  # 20
        (-170.79, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4478496A/example-6")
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
