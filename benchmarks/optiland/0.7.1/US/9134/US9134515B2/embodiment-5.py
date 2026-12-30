"""Telephoto lens, 16 elements, 135 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d16, d18, d19, d21, d26
    1: (INF, 3.6, 30.06, 0.99, 1.49, 20.33, 25.34),
    2: (333.39, 18.72, 14.94, 0.99, 1.49, 9.5, 36.17),
    3: (204.8, 32.66, 1.0, 0.99, 1.49, 0.99, 44.68),
}


def rows(d11, d16, d18, d19, d21, d26):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (173.868, 7.98, 1.48749),  # 1
        (-76.348, 4.79, None),
        (-63.297, 1.8, 1.8061),
        (358.013, 1.0, None),
        (120.926, 7.44, 1.497),  # 5
        (-87.964, 0.5, None),
        (155.327, 3.15, 1.85026),
        (-2968.645, 0.5, None),
        (54.599, 1.39, 1.83481),
        (34.37, 8.79, 1.48749),  # 10
        (451.321, d11, None),
        (-209.457, 1.5, 1.7725),
        (55.859, 5.21, None),
        (-92.666, 2.2, 1.6516),
        (61.676, 4.85, 1.84666),  # 15
        (-389.649, d16, None),
        (634.438, 3.41, 1.60311),
        (-107.021, d18, None),
        (INF, d19, None),
        (-393.543, 1.5, 1.53172),  # 20
        (187.526, d21, None),
        (47.021, 6.21, 1.72916),
        (-266.925, 0.28, None),
        (49.196, 7.61, 1.497),
        (-49.302, 1.6, 1.56732),  # 25
        (25.28, d26, None),
        (-37.909, 1.6, 1.60342),
        (-76.83, 0.25, None),
        (44.101, 3.16, 1.72916),
        (63.337, 46.5, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9134515B2/embodiment-5")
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
