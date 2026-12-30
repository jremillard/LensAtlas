"""Zoom reproduction lens, 6 elements, 328.45 to 346.99 mm. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d2, d6, d7, d11, d13
    1: (633.55118, 1.32131, 10.617455, 10.617455, 1.32131, 639.1644),
    2: (713.07223, 1.74549, 10.193275, 10.193275, 1.74549, 559.8467),
    3: (801.66997, 3.40436, 8.534145, 8.534145, 3.40436, 472.0272),
}


def rows(d2, d6, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (63.59093, 18.3327, 1.5891),  # 1
        (803.84066, d2, None),
        (944.25897, 7.48157, 1.5919),
        (50.66843, 9.55523, None),
        (90.96731, 7.83895, 1.6031),  # 5
        (156.23565, d6, None),
        (INF, d7, None),
        (-156.23565, 7.83895, 1.6031),
        (-90.96731, 9.55523, None),
        (-50.66843, 7.48157, 1.5919),  # 10
        (-944.25897, d11, None),
        (-803.84066, 18.3327, 1.5891),
        (-63.59093, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4061419A/embodiment")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
