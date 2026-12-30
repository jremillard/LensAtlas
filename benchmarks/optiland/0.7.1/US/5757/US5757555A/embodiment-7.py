"""Camera lens, 7 elements, 392 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d10
    1: (INF, 70.48853, 26.16397),
    2: (3618.8632, 92.24475, 4.40775),
}


def rows(d6, d10):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (127.9976, 4.0, 1.748099),  # 1
        (91.0722, 9.0, 1.49782),
        (-43479.007, 44.8, None),
        (84.5144, 2.9, 1.79631),
        (57.3091, 8.0, 1.518601),  # 5
        (120.9867, d6, None),
        (-114.1307, 5.0, 1.860741),
        (-94.8176, 1.2, None),
        (-141.5534, 3.6, 1.5168),
        (97.7157, d10, None),  # 10
        (INF, 2.0, None),
        (201.8588, 5.0, 1.49782),
        (-187.3094, 194.385448, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5757555A/embodiment-7")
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
