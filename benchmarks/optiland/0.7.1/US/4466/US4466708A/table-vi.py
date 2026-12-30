"""Zoom lens, 11 elements, 72 to 196.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19
    1: (1.5, 45.48, 37.643),
    2: (22.74, 23.14, 37.02317),
    3: (30.29, 1.5, 36.27171),
}


def rows(d5, d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (96.76, 6.5, 1.517),  # 1
        (-187.65, 0.2, None),
        (93.47, 8.1, 1.517),
        (-116.67, 3.5, 1.755),
        (589.22, d5, None),  # 5
        (557.43, 2.0, 1.691),
        (41.2, 4.0, None),
        (-49.37, 2.0, 1.64),
        (25.9, 5.35, 1.679),
        (522.41, d10, None),  # 10
        (52.43, 3.7, 1.565),
        (-126.28, 0.2, None),
        (32.66, 6.8, 1.517),
        (-71.33, 2.73, 1.785),
        (99.3, 43.53, None),  # 15
        (-18.06, 2.0, 1.744),
        (-38.92, 0.2, None),
        (151.19, 3.4, 1.663),
        (-66.42, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4466708A/table-vi")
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
