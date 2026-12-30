"""Zoom lens, 9 elements, 26.3 to 9.2 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d10, d18, d20
    1: (14.736, 1.9, 1.8, 3.0, 2.607482),
    2: (5.614, 11.021, 1.223, 3.577, 2.607686),
    3: (0.8, 15.836, 1.722, 3.078, 2.607474),
}


def rows(d4, d9, d10, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (27.495, 1.3, 1.80518),  # 1
        (17.599, 1.3, None),
        (19.3, 5.6, 1.691),
        (-139.004, d4, None),
        (18.486, 0.9, 1.7725),  # 5
        (10.17, 3.0, None),
        (-17.232, 0.9, 1.6935),
        (11.259, 2.6, 1.80518),
        (69.596, d9, None),
        (INF, d10, None),  # 10
        (10.858, 3.1, 1.7725),
        (-117.81, 3.0, None),
        (-12.4, 3.5, 1.80518),
        (13.84, 0.9, None),
        (76.945, 2.9, 1.7725),  # 15
        (-13.904, 0.1, None),
        (13.793, 3.3, 1.7725),
        (-190.016, d18, None),
        (INF, 8.6, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-26")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
