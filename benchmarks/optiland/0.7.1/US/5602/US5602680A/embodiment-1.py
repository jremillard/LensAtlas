"""Zoom projection lens, 10 elements, 90 to 34.9 mm, f/11 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18, d20
    1: (1.0, 36.06, -0.1010158),
    2: (11.9, 15.85, -0.1419395),
    3: (31.44, 3.81, -0.02472629),
}


def rows(d4, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-39.41, 1.2, 1.6968),  # 1
        (160.65, 1.06, 1.8052),
        (-633.51, 0.45, None),
        (INF, d4, None),
        (62.08, 3.92, 1.5014),  # 5
        (-87.76, 0.3, None),
        (17.82, 7.8, 1.4952),
        (-209.23, 0.2, None),
        (16.94, 6.5, 1.4983),
        (-39.67, 1.52, 1.9135),  # 10
        (14.36, 2.68, None),
        (31.58, 6.0, 1.6734),
        (-11.98, 1.58, 1.9326),
        (-40.45, 6.25, None),
        (-14.99, 1.99, 1.7725),  # 15
        (95.48, 2.38, None),
        (74.12, 5.68, 1.6734),
        (-44.02, d18, None),
        (INF, 3.0, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5602680A/embodiment-1")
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
