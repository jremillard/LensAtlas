"""Macro lens down to life size, 45.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d14, d18
    1: (INF, 0.8959, 42.203),
    2: (56.9, 18.906, 60.213),
}


def rows(d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (31.6199, 1.5, 1.6968),  # 1
        (16.7527, 5.5085, None),
        (35.0056, 3.0, 1.71736),
        (112.245, 1.0, None),
        (21.0899, 3.8, 1.72),  # 5
        (-113.6018, 1.0, None),
        (-236.0144, 1.5, 1.62004),
        (16.2037, 4.0, None),
        (INF, 4.0, None),
        (-18.5743, 2.0, 1.71736),  # 10
        (43.759, 5.0, 1.72),
        (-19.9225, 0.2, None),
        (77.1221, 3.5, 1.7725),
        (-69.501, d14, None),
        (102.0026, 1.0, 1.6968),  # 15
        (36.4508, 1.3, None),
        (160.8567, 3.0, 1.64769),
        (-160.8567, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7009779B2/embodiment")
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
lens = build(table)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
