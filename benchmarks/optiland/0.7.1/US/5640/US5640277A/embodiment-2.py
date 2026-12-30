"""Camera lens, 10 elements, 85 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d18
    1: (INF, 17.7992, 1.1997),
    2: (837.59, 7.4554, 11.5435),
}


def rows(d8, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (82.1305, 4.6, 1.603),  # 1
        (142.2969, 0.1, None),
        (50.1028, 9.6, 1.59319),
        (180.9466, 0.1, None),
        (43.2464, 7.0, 1.79631),  # 5
        (50.6525, 4.0, None),
        (85.0525, 2.4, 1.71736),
        (29.0685, d8, None),
        (39.2512, 4.8, 1.80454),
        (198.2455, 2.5, None),  # 10
        (-126.0081, 2.0, 1.6727),
        (36.9324, 4.0, None),
        (INF, 4.0, None),
        (-36.6878, 1.8, 1.68893),
        (158.8503, 8.0, 1.86994),  # 15
        (-46.1165, 0.1, None),
        (84.9089, 4.0, 1.78797),
        (-151.1095, d18, None),
        (-177.6658, 2.0, 1.7481),
        (-150.9493, 38.1199, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5640277A/embodiment-2")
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
print(json.dumps(out))
