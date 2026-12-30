"""Camera lens, 9 elements, 86 mm, f/1.45. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d7, d18
    1: (INF, 15.10219, 38.068241),
    2: (731.5216, 4.28681, 48.878241),
}


def rows(d7, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (47.1005, 11.2, 1.603),  # 1
        (389.6297, 0.1, None),
        (43.205, 7.6, 1.804),
        (64.2685, 4.23, None),
        (193.6555, 2.3, 1.6727),  # 5
        (28.1335, 10.7, None),
        (INF, d7, None),
        (51.1641, 3.6, 1.7725),
        (-1655.5923, 3.3, None),
        (-46.105, 1.5, 1.58144),  # 10
        (49.806, 6.0, None),
        (-44.6366, 1.4, 1.58144),
        (62.8163, 7.3, 1.7725),
        (-38.9308, 0.1, None),
        (93.9046, 3.4, 1.6968),  # 15
        (-187.3176, 2.29, None),
        (-57.0412, 2.0, 1.7725),
        (-59.6536, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7924511B2/example-4")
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
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
