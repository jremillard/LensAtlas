"""Telecentric lens for magnifications around 1, NA 0.068, first embodiment. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 51.16  # of the object

POSITIONS = {  # d3, d7, d10
    1: (73.8, 93.8, 51.49),
    2: (83.8, 83.8, 51.16),
    3: (93.8, 73.8, 51.43),
}


def rows(d3, d7, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (42.4, 16.0, 1.564),  # 1
        (-24.8, 3.2, 1.744),
        (-232.0, d3, None),
        (92.8, 1.6, 1.67),
        (24.8, 8.0, 1.623),  # 5
        (-24.8, 1.6, 1.67),
        (-92.8, d7, None),
        (232.0, 3.2, 1.744),
        (24.8, 16.0, 1.564),
        (-42.4, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4867545A/first-embodiment")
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
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
