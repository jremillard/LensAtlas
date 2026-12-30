"""Camera lens, 9 elements, 40 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d3, d13
    1: (INF, 12.5, 1.2),
    2: (78.806, 12.3875, 16.3191),
    3: (38.449, 12.5, 31.2385),
}


def rows(d3, d13):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (26.4826, 1.85, 1.744),  # 1
        (13.5172, 3.35, 1.78472),
        (13.7673, d3, None),
        (37.3029, 6.1, 1.7725),
        (-17.7447, 1.5, 1.54814),  # 5
        (2349.4438, 2.5, None),
        (INF, 7.2, None),
        (-24.6368, 1.4, 1.74077),
        (49.4961, 1.7, None),
        (-44.0723, 3.3, 1.6516),  # 10
        (-21.6733, 0.24, None),
        (56.9313, 3.9, 1.741),
        (-36.289, d13, None),
        (-331.4266, 1.6, 1.7725),
        (39.0571, 1.0, None),  # 15
        (57.2603, 3.6, 1.54814),
        (-58.836, 39.816906, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8395849B2/table-6")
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
