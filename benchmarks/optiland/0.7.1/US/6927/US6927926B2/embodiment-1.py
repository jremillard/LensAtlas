"""Telephoto lens with internal focusing, 12 elements, 300 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d13, d16, d22
    1: (INF, 63.4367, 24.9984, 10.611, 98.51788),
    2: (2045.7, 88.3722, 0.06286, 15.9865, 93.11701),
}


def rows(d8, d13, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (229.2379, 5.0, 1.68893),  # 1
        (148.0, 0.5, None),
        (140.4975, 17.0, 1.497),
        (-395.6516, 1.3623, None),
        (158.1253, 15.5797, 1.497),  # 5
        (1387.1079, 3.2209, None),
        (-526.0821, 7.4367, 1.834),
        (-11440.0, d8, None),
        (-626.9255, 10.0, 1.84666),
        (-124.2513, 3.7428, 1.6134),  # 10
        (-590.4502, 6.0619, None),
        (-215.486, 4.1957, 1.6968),
        (103.4939, d13, None),
        (84.7418, 4.5793, 1.68893),
        (56.0348, 12.0, 1.497),  # 15
        (-131.4268, d16, None),
        (INF, 5.2726, None),
        (-86.566, 5.0, 1.56732),
        (80.5755, 8.0, 1.8061),
        (-156.6797, 5.0, None),  # 20
        (61.802, 5.0, 1.6968),
        (40.966, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927926B2/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
