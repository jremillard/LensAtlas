"""Zoom lens, 18 elements, 35.105 to 104.999 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d22, d30
    1: (2.0, 27.224, 9.866, 36.57375),
    2: (19.266, 15.666, 4.158, 42.28209),
    3: (34.09, 3.0, 2.0, 44.44041),
}


def rows(d5, d12, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (117.842, 2.0, 1.80518),  # 1
        (59.774, 8.0, 1.62299),
        (519.689, 0.2, None),
        (46.841, 6.0, 1.6968),
        (107.461, d5, None),  # 5
        (190.981, 1.2, 1.816),
        (18.527, 6.55, None),
        (-55.368, 2.3, 1.80518),
        (-33.225, 1.2, 1.816),
        (181.151, 0.2, None),  # 10
        (40.259, 2.5, 1.80518),
        (300.512, d12, None),
        (49.561, 4.5, 1.62299),
        (-21.215, 1.0, 1.80518),
        (-49.873, 0.2, None),  # 15
        (28.701, 3.0, 1.6968),
        (-99.568, 2.66, None),
        (-906.891, 2.5, 1.80518),
        (-30.319, 1.2, 1.816),
        (130.557, 2.6, None),  # 20
        (-35.388, 1.0, 1.7859),
        (37.388, d22, None),
        (-49.083, 3.0, 1.713),
        (-25.651, 1.0, 1.80518),
        (-28.457, 0.2, None),  # 25
        (353.178, 1.0, 1.834),
        (23.128, 6.5, 1.51633),
        (-40.087, 0.2, None),
        (32.778, 7.0, 1.51633),
        (57.268, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4501475A/embodiment-1")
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
