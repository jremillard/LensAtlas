"""Camera lens, 9 elements, 40 mm, f/2.82. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d4, d14
    1: (INF, 12.4231, 2.1725),
    2: (80.382, 12.1244, 16.5637),
    3: (40.405, 12.0004, 30.9649),
}


def rows(d4, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (26.1179, 3.35, 1.80518),  # 1
        (38.5567, 0.3, None),
        (28.309, 1.85, 1.744),
        (12.414, d4, None),
        (36.7256, 6.1, 1.7725),  # 5
        (-15.6437, 1.5, 1.54814),
        (214.8756, 3.0, None),
        (INF, 3.0, None),
        (-21.4651, 1.4, 1.74077),
        (62.7506, 1.7, None),  # 10
        (-68.6301, 3.3, 1.6516),
        (-21.4842, 0.24, None),
        (102.3954, 3.9, 1.741),
        (-32.9686, d14, None),
        (-203.3365, 1.6, 1.7725),  # 15
        (25.9553, 0.8, None),
        (27.2693, 4.7, 1.54814),
        (-59.241, 38.498266, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8395849B2/table-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
