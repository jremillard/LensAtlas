"""Micro film reader printer lens, 39.59 mm, magnification 1/25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 0.0  # of the object

POSITIONS = {  # d2, d13
    1: (998.044, 24.6343),
    2: (1018.243, 24.60219),
}


def rows(d2, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, 4.762, 1.523),  # 1
        (INF, d2, None),
        (19.6416, 1.86, 1.648),
        (10.6482, 4.5, 1.713),
        (38.6019, 0.2, None),  # 5
        (10.1979, 2.66, 1.755),
        (7.7827, 4.662, None),
        (INF, 6.145, None),
        (-10.3662, 1.65, 1.625),
        (-108.48, 3.21, 1.713),  # 10
        (-15.1402, 0.2, None),
        (-207.643, 3.875, 1.734),
        (-25.5152, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4991946A/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
