"""Telecentric lens for magnifications around 1, NA 0.08, second embodiment. Optiland 0.7.1.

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
DISTANCE = 43.5  # of the object

POSITIONS = {  # d3, d6, d9, d12
    1: (89.1, 0.1, 112.0, 43.5),
    2: (100.0, 1.2, 100.0, 43.5),
    3: (112.0, 0.1, 89.1, 43.5),
}


def rows(d3, d6, d9, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (1180.0, 4.0, 1.728),  # 1
        (38.0, 20.0, 1.67),
        (-64.0, d3, None),
        (115.0, 2.0, 1.607),
        (37.8, 3.0, 1.569),  # 5
        (INF, d6, None),
        (INF, 3.0, 1.569),
        (-37.8, 2.0, 1.607),
        (-115.0, d9, None),
        (64.0, 20.0, 1.67),  # 10
        (-38.0, 4.0, 1.728),
        (-1180.0, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4867545A/second-embodiment")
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
