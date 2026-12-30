"""Zoom lens, 10 elements, 100 to 153.8 mm, f/4.63 to 7.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d13, d21
    1: (3.1, 22.26, 19.109662),
    2: (5.31, 2.19, 72.424624),
}


def rows(d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (51.7343, 4.17, 1.75281),  # 1
        (94.0155, 4.73, None),
        (-64.4647, 2.66, 1.70465),
        (283.7263, 9.51, None),
        (-280.7411, 4.07, 1.51047),  # 5
        (-109.3292, 0.18, None),
        (55.503, 1.98, 1.64465),
        (32.1745, 0.29, None),
        (35.5499, 7.79, 1.48951),
        (-66.8, d10, None),  # 10
        (INF, 5.7, None),
        (177.0088, 9.31, 1.64796),
        (-1922.5486, d13, None),
        (-111.1019, 9.2, 1.49383),
        (-36.7569, 4.68, None),  # 15
        (-38.2637, 3.1, 1.49835),
        (-162.2179, 8.32, None),
        (-38.5418, 4.16, 1.80501),
        (-155.5066, 0.22, None),
        (-147.5118, 4.71, 1.80144),  # 20
        (-110.6366, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6040948A/table-1")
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
print(json.dumps(out))
