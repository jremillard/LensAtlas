"""Projector zoom lens, 11 elements, 48.1 to 72 mm, f/2.3 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d13, d22
    1: (12.554, 13.021, 15.345, 17.50238),
    2: (7.167, 23.655, 10.1, 17.44947),
    3: (3.469, 34.393, 3.059, 17.40644),
}


def rows(d4, d10, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (152.866, 2.0, 1.5168),  # 1
        (40.191, 8.2, None),
        (-49.693, 2.0, 1.48749),
        (179.593, d4, None),
        (-730.648, 5.0, 1.7725),  # 5
        (-65.073, 0.9, None),
        (54.348, 8.1, 1.7725),
        (-58.417, 2.0, 1.84666),
        (-172.569, 8.7, None),
        (INF, d10, None),  # 10
        (-56.362, 2.0, 1.7995),
        (33.419, 5.2, 1.80518),
        (134.714, d13, None),
        (-133.987, 2.0, 1.84666),
        (73.412, 11.6, 1.48749),  # 15
        (-46.534, 0.2, None),
        (192.786, 8.8, 1.62299),
        (-86.048, 0.2, None),
        (77.227, 9.3, 1.62299),
        (-363.873, 0.0, None),  # 20
        (INF, 44.0, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075653A/lens-table-2")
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
