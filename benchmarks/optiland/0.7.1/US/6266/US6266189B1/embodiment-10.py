"""Zoom lens, 13 elements, 82.2 to 233.6 mm, f/4.6 to 6.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25
    1: (3.3, 20.004, 20.26, 29.191347),
    2: (27.89, 4.713, 9.024, 54.049297),
    3: (41.425, 1.036, 0.874, 70.21982),
}


def rows(d5, d13, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (100.722, 1.7, 1.61293),  # 1
        (49.221, 6.46, 1.4931),
        (-1678.106, 0.1, None),
        (56.111, 3.82, 1.4931),
        (859.262, d5, None),  # 5
        (-69.399, 1.83, 1.713),
        (34.412, 3.0, None),
        (38.193, 2.75, 1.67339),
        (1893.115, 2.0, None),
        (-35.714, 1.215, 1.51728),  # 10
        (-29.097, 2.0, None),
        (-24.999, 1.215, 1.51728),
        (-30.588, d13, None),
        (INF, 1.38, None),
        (60.855, 1.3, 1.84666),  # 15
        (26.095, 2.46, None),
        (41.45, 2.84, 1.5168),
        (-111.975, 0.4, None),
        (35.623, 4.55, 1.5168),
        (-42.96, d20, None),  # 20
        (206.481, 1.08, 1.713),
        (24.106, 1.54, None),
        (-195.003, 3.48, 1.67339),
        (-18.789, 1.13, 1.7545),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6266189B1/embodiment-10")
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
