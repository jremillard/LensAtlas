"""Zoom lens, 8 elements, 111.47 to 117 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d14
    1: (INF, 6.04, 16.3, 78.60302),
    2: (5923.06, 6.95, 15.39, 78.60301),
    3: (861.33, 12.8, 9.53, 78.60296),
}


def rows(d6, d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (115.627, 6.6, 1.497),  # 1
        (-149.374, 1.38, None),
        (43.167, 9.3, 1.5924),
        (-245.837, 0.47, None),
        (-171.834, 2.76, 1.62588),  # 5
        (83.284, d6, None),
        (-111.922, 4.2, 1.84666),
        (-49.734, 2.0, 1.56013),
        (36.364, d9, None),
        (-60.922, 1.5, 1.68893),  # 10
        (103.861, 5.46, 1.804),
        (-79.647, 0.2, None),
        (-549.868, 4.28, 1.803),
        (-71.583, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6532342B2/embodiment-3")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
