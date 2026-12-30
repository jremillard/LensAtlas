"""Zoom lens, 7 elements, 1 to 3 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.051  # no value depends on it

POSITIONS = {  # d4, d8, d10, d14
    1: (3.24, 0.12, 0.85, 0.6784832),
    2: (2.1, 0.12, 1.99, 0.6334338),
    3: (1.14, 0.15, 2.92, 0.7102466),
}


def rows(d4, d8, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (54.17, 0.13, 1.805),  # 1
        (-5.77, 0.005, None),
        (-26.81, 0.09, 1.656),
        (1.19, d4, None),
        (1.35, 0.22, 1.713),  # 5
        (-4.17, 0.005, None),
        (0.77, 0.19, 1.697),
        (2.36, d8, None),
        (46.38, 0.16, 1.805),
        (0.5, d10, None),  # 10
        (1.05, 0.05, 1.806),
        (0.87, 0.005, None),
        (0.88, 0.17, 1.493),
        (-5.02, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4249798A/table-ix")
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
