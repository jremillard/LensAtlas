"""Zoom lens, 11 elements, 9.28 to 26.176 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d28
    1: (0.6, 0.689, 16.603, 0.2502816),
    2: (9.413, 1.468, 7.012, 0.2501723),
    3: (16.561, 0.5, 0.832, 0.2500409),
}


def rows(d4, d8, d10, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (26.5275, 1.7, 1.84666),  # 1
        (20.1365, 0.45, None),
        (21.6926, 6.1, 1.6968),
        (1445.5992, d4, None),
        (65.3019, 0.9, 1.6968),  # 5
        (10.5838, 3.7, None),
        (-20.8855, 1.0, 1.6968),
        (37.8092, d8, None),
        (25.2048, 2.3, 1.84666),
        (-194.5321, d10, None),  # 10
        (INF, 4.0, None),
        (46.3725, 6.0, 1.60311),
        (-18.4307, 1.6, None),
        (-10.702, 1.2, 1.84666),
        (-21.1903, 5.639, None),  # 15
        (-78.4887, 3.7, 1.6968),
        (-19.0712, 0.15, None),
        (61.8691, 4.3, 1.6968),
        (-28.7655, 0.15, None),
        (43.1682, 2.7, 1.6968),  # 20
        (-90.4107, 1.4, None),
        (-22.702, 1.2, 1.84666),
        (-103.0298, 1.0, None),
        (INF, 8.9, 1.51633),
        (INF, 5.1, 1.54771),  # 25
        (INF, 1.5, None),
        (INF, 1.3, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-10")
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
