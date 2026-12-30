"""Zoom lens for a copying machine, 8 elements, magnification 0.64 to 1.414, f/6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d9, d15, d17
    1: (488.78, 5.808, 6.192, 4.284, 7.716, 298.0116),
    2: (468.232, 3.55, 8.45, 6.955, 5.045, 318.6065),
    3: (393.396, 0.5, 11.5, 11.5, 0.5, 393.3958),
    4: (318.651, 5.045, 6.955, 8.45, 3.55, 468.143),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (297.217, 3.5, 1.57501),  # 1
        (141.905, d2, None),
        (46.092, 9.0, 1.744),
        (152.526, 2.5, None),
        (159.199, 3.0, 1.62588),  # 5
        (35.811, 2.8, None),
        (59.139, 4.8, 1.67003),
        (117.709, d8, None),
        (INF, d9, None),
        (-117.709, 4.8, 1.67003),  # 10
        (-59.139, 2.8, None),
        (-35.811, 3.0, 1.62588),
        (-159.199, 2.5, None),
        (-152.526, 9.0, 1.744),
        (-46.092, d15, None),  # 15
        (-141.905, 3.5, 1.57501),
        (-297.217, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4805999A/table-5")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
print(json.dumps(out))
