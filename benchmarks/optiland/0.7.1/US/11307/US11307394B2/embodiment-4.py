"""Telephoto lens, 16 elements, 778.44 mm, f/5.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d16, d19, d24
    1: (INF, 69.27, 1.0, 54.46),
    2: (506.04, 8.17, 106.56, 10.0),
}


def rows(d16, d19, d24):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (580.0, 6.0, 1.51633),  # 1
        (1000.0, 1.0, None),
        (239.25, 15.38, 1.43387),
        (-1020.527, 50.0, None),
        (158.349, 14.99, 1.43387),  # 5
        (-1414.545, 0.86, None),
        (-802.141, 4.45, 1.804),
        (348.886, 1.0, None),
        (89.605, 14.2, 1.497),
        (232.381, 1.0, None),  # 10
        (110.039, 5.0, 1.651),
        (68.461, 111.6, None),
        (INF, 0.0, None),
        (75.237, 3.71, 1.68893),
        (118.008, 2.0, 1.883),  # 15
        (55.673, d16, None),
        (58.154, 1.9, 1.90366),
        (53.343, 5.46, 1.497),
        (-291.57, d19, None),
        (57.951, 2.75, 1.8081),  # 20
        (180.26, 1.62, 1.7725),
        (33.084, 1.94, None),
        (-1220.867, 1.57, 1.741),
        (70.625, d24, None),
        (56.298, 3.3, 1.60562),  # 25
        (61.864, 53.61, None),
        (181.266, 10.28, 1.65412),
        (-60.671, 2.0, 1.8081),
        (-118.632, 48.66, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11307394B2/embodiment-4")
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
