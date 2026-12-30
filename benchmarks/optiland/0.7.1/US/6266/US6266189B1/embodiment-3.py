"""Zoom lens, 13 elements, 82.6 to 234 mm, f/4.6 to 5.95. Optiland 0.7.1.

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

POSITIONS = {  # d5, d9, d13, d20, d25
    1: (3.3, 2.5, 29.756, 18.926, 29.185327),
    2: (28.301, 4.0, 11.469, 8.308, 51.295263),
    3: (41.7, 7.5, 1.306, 0.874, 70.14755),
}


def rows(d5, d9, d13, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (58.9, 1.7, 1.61293),  # 1
        (34.284, 6.46, 1.4931),
        (-300.89, 0.1, None),
        (63.185, 3.82, 1.4931),
        (98.931, d5, None),  # 5
        (-74.716, 1.83, 1.713),
        (29.553, 1.0, None),
        (23.424, 1.215, 1.51728),
        (39.791, d9, None),
        (36.855, 1.215, 1.51728),  # 10
        (21.931, 1.0, None),
        (29.252, 2.75, 1.67339),
        (212.765, d13, None),
        (INF, 1.38, None),
        (62.924, 1.3, 1.84666),  # 15
        (28.043, 2.46, None),
        (45.986, 2.84, 1.5168),
        (-86.763, 0.4, None),
        (32.661, 4.55, 1.5168),
        (-50.825, d20, None),  # 20
        (149.097, 1.08, 1.713),
        (24.519, 1.54, None),
        (-121.815, 3.48, 1.67339),
        (-18.056, 1.13, 1.7545),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6266189B1/embodiment-3")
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
