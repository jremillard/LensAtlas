"""Lens of a direct imagesetter, 25 times smaller, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.45  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d28
    1: (17.25, 360.48, 19.66324),
    2: (100.0, 360.48, 19.53417),
}


def rows(d2, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (INF, 47.0, 1.52485),  # 1
        (-370.0, d2, None),
        (198.8, 18.0, 1.4948),
        (-533.0, 69.4, None),
        (-73.562, 5.0, 1.63114),  # 5
        (81.685, 19.92, None),
        (135.029, 9.8, 1.4948),
        (-65.656, 28.89, None),
        (189.224, 2.0, 1.50347),
        (19.82, 6.5, None),  # 10
        (45.983, 3.5, 1.71354),
        (-112.3, 7.32, None),
        (9.797, 5.3, 1.50347),
        (71.564, 0.28, None),
        (24.903, 1.2, 1.66888),  # 15
        (8.164, 5.0, None),
        (INF, 4.0, None),
        (-5.65, 1.2, 1.66888),
        (-24.77, 4.0, 1.50347),
        (-8.925, 0.25, None),  # 20
        (-18.87, 4.0, 1.4948),
        (-12.676, 0.2, None),
        (94.898, 3.5, 1.4948),
        (-105.792, 0.1, None),
        (38.083, 3.5, 1.4948),  # 25
        (-155.523, 0.1, None),
        (29.723, 3.0, 1.50347),
        (-211.054, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5745296A/table-5")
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
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
