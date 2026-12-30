"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d18, d23, d27
    1: (1.0, 32.772, 27.473, 3.607, 6.717876),
    2: (19.71, 14.062, 24.446, 6.634, 6.71711),
    3: (32.772, 1.0, 28.08, 3.0, 6.718674),
}


def rows(d6, d11, d18, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (151.7233, 1.5, 1.80518),  # 1
        (59.3632, 0.08, None),
        (60.4104, 7.1, 1.60311),
        (-195.3134, 0.15, None),
        (42.4112, 4.9, 1.6968),  # 5
        (126.825, d6, None),
        (74.3595, 1.0, 1.834),
        (16.6897, 6.9, None),
        (-21.4114, 1.0, 1.6779),
        (26.0921, 3.9, 1.84666),  # 10
        (-132.3403, d11, None),
        (1504.2944, 2.5, 1.834),
        (-64.568, 0.15, None),
        (65.3163, 3.0, 1.7725),
        (-152.087, 1.3, None),  # 15
        (-44.1309, 1.2, 1.84666),
        (-299.795, 1.7, None),
        (INF, d18, None),
        (403.8921, 3.3, 1.7725),
        (-47.6736, 0.15, None),  # 20
        (33.1981, 6.3, 1.6968),
        (-31.7379, 1.2, 1.84666),
        (3541.3418, d23, None),
        (INF, 14.0, 1.51633),
        (INF, 1.0, None),  # 25
        (INF, 6.0, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4818083A/embodiment-8")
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
