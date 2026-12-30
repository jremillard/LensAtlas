"""Zoom lens for optical printers and caption stands, magnification 0.25 to 1, sixteen elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d13, d22
    1: (398.55, 2.361, 90.266, 3.845),
    2: (355.05, 45.861, 46.766, 47.345),
    3: (311.55, 89.361, 3.266, 90.845),
}


def rows(d7, d13, d22):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (INF, 3.0, 1.6965),  # 1
        (103.0, 6.0, 1.697),
        (-202.4481, 0.1, None),
        (109.0, 5.5, 1.697),
        (-184.0, 0.05, None),  # 5
        (-175.8, 3.0, 1.6965),
        (264.6, d7, None),
        (-102.27, 2.0, 1.4645),
        (83.83, 3.5, 1.74),
        (163.92, 1.5, None),  # 10
        (-200.32, 2.0, 1.4645),
        (59.82, 3.5, 1.74),
        (91.8607, d13, None),
        (1991.4, 3.0, 1.613099),
        (200.0, 6.0, 1.60875),  # 15
        (-185.8, 0.1, None),
        (-212.8, 5.0, 1.60875),
        (-91.9756, 0.1, None),
        (INF, 6.0, 1.60875),
        (-65.0, 3.0, 1.613099),  # 20
        (65.0, 6.0, 1.60875),
        (INF, d22, None),
        (93.22, 7.0, 1.6035),
        (-135.83, 0.5, None),
        (-114.63, 3.0, 1.613099),  # 25
        (242.8, 141.53, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4336996A/table")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
