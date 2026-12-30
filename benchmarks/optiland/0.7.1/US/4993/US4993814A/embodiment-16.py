"""Zoom lens, 5 elements, 14.3 to 23 mm, f/3.5 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.71  # no value depends on it

POSITIONS = {  # d2, d9, d11
    1: (15.246, 0.01, 12.12921),
    2: (10.02, 1.566, 12.12938),
    3: (2.8, 5.024, 12.12934),
}


def rows(d2, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (45.45, 1.6, 1.60311),  # 1
        (12.329, d2, None),
        (INF, 1.1, None),
        (10.531, 2.9, 1.7856),
        (-33.841, 2.5, None),  # 5
        (-9.041, 2.3, 1.7552),
        (11.399, 0.9, None),
        (35.151, 3.2, 1.7725),
        (-9.49, d9, None),
        (INF, 8.0, 1.5168),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-16")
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
