"""Zoom lens, 8 elements, 41 to 58.2 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (21.78, 37.682843),
    2: (1.33, 46.795197),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (1430.844, 3.42, 1.6825),  # 1
        (-78.0, 0.18, None),
        (-90.88, 1.46, 1.83481),
        (27.915, 4.91, None),
        (33.881, 3.48, 1.69895),  # 5
        (107.95, d6, None),
        (57.855, 3.23, 1.816),
        (-212.5, 2.11, None),
        (23.205, 2.84, 1.81554),
        (34.5, 0.1, None),  # 10
        (19.35, 3.54, 1.64),
        (38.667, 1.38, None),
        (60.35, 1.3, 1.84666),
        (14.4, 8.84, None),
        (-13639.246, 3.96, 1.883),  # 15
        (-56.177, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4251132A/embodiment-1")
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
