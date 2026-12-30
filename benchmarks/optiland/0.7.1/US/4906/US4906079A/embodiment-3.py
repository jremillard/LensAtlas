"""Zoom lens, 9 elements, 8.2641 to 23.213 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d8, d10, d25
    1: (0.6, 1.049, 13.466, 1.197565),
    2: (7.614, 1.814, 5.687, 1.197688),
    3: (13.283, 1.0, 0.832, 1.197872),
}


def rows(d4, d8, d10, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (24.7617, 1.2, 1.84666),  # 1
        (17.1917, 0.5, None),
        (17.9233, 8.0, 1.7725),
        (292.8233, d4, None),
        (50.4082, 0.9, 1.6968),  # 5
        (8.4202, 3.4, None),
        (-16.725, 0.9, 1.6968),
        (35.7904, d8, None),
        (21.857, 2.0, 1.84666),
        (-326.2179, d10, None),  # 10
        (INF, 1.5, None),
        (9.3737, 2.5, 1.7495),
        (-14.4963, 1.1838, None),
        (-7.3176, 1.0, 1.84666),
        (10.8802, 1.8442, None),  # 15
        (-14.1044, 2.3, 1.60311),
        (-7.2266, 0.15, None),
        (23.7943, 3.8, 1.60311),
        (-12.2012, 2.0, None),
        (INF, 8.6, 1.51633),  # 20
        (INF, 1.0, 1.51633),
        (INF, 4.0, 1.54771),
        (INF, 0.8, None),
        (INF, 1.7, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
