"""Zoom lens for reproduction, magnification -0.1890 to -0.3780. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 2.0  # of the object

POSITIONS = {  # d2, d6, d20, d22
    1: (232.9812, 28.895, 17.9788, 1.199622),
    2: (237.8757, 14.705, 27.2733, 1.199495),
    3: (232.9918, 1.806, 45.0522, 1.200409),
}


def rows(d2, d6, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 3.0, 1.52428),  # 1
        (INF, d2, None),
        (-267.8331, 1.2, 1.77651),
        (31.1151, 4.4, None),
        (37.1492, 3.4, 1.67765),  # 5
        (175.9009, d6, None),
        (40.8315, 2.5, 1.84503),
        (-91.0419, 0.1, None),
        (22.7155, 4.2, 1.49926),
        (-45.9596, 1.2, 1.80945),  # 10
        (34.2655, 1.0, None),
        (INF, 5.35, None),
        (28.6194, 1.2, 1.75455),
        (18.2542, 13.5, None),
        (223.7545, 3.4, 1.62287),  # 15
        (-36.3454, 15.0, None),
        (-22.6389, 3.0, 1.58482),
        (-20.1673, 2.5, None),
        (-23.0902, 1.2, 1.48914),
        (-165.6851, d20, None),  # 20
        (INF, 0.8, 1.52428),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5764426A/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
