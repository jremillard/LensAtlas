"""Symmetrical lens of a flat-bed document scanner, 10 elements, 1 : 1. Optiland 0.7.1.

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
DISTANCE = 1014.6639  # of the object

POSITIONS = {  # d4, d21
    1: (6.35, 1014.664),
    2: (23.9522, 1014.663),
}


def rows(d4, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (4837.938, 6.35, 1.64769),  # 1
        (460.9846, 0.0762, None),
        (472.71178, 7.62, 1.62041),
        (-657.606, d4, None),
        (164.4904, 8.89, 1.6516),  # 5
        (493.3188, 5.08, None),
        (125.7046, 15.24, 1.60562),
        (101.4222, 16.383, None),
        (-463.1436, 6.35, 1.53172),
        (463.1436, 3.81, None),  # 10
        (INF, 3.81, None),
        (-463.1436, 6.35, 1.53172),
        (463.1436, 16.383, None),
        (-101.4222, 15.24, 1.60562),
        (-125.7046, 5.08, None),  # 15
        (-493.3188, 8.89, 1.6516),
        (-164.4904, 6.35, None),
        (657.606, 7.62, 1.62041),
        (-472.71178, 0.0762, None),
        (-460.9846, 6.35, 1.64769),  # 20
        (-4837.938, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4266252A/table-a")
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
