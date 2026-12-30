"""Macro lens with image stabilizer, magnification 0 to -1, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d20
    1: (INF, 2.5, 42.79006),
    2: (148.95, 42.091, 42.80948),
}


def rows(d10, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (58.52, 5.5, 1.7859),  # 1
        (-270.61, 0.2, None),
        (40.87, 4.5, 1.7859),
        (161.56, 2.0, None),
        (-287.15, 1.8, 1.80518),  # 5
        (34.75, 16.0, None),
        (4327.56, 1.8, 1.69895),
        (46.73, 2.0, None),
        (60.05, 4.0, 1.8061),
        (-70.35, d10, None),  # 10
        (194.63, 3.5, 1.80518),
        (-45.84, 1.5, 1.7725),
        (30.78, 4.0, None),
        (-54.38, 1.5, 1.6516),
        (86.55, 2.5, None),  # 15
        (70.87, 4.5, 1.6968),
        (-87.16, 0.2, None),
        (67.07, 1.8, 1.80518),
        (35.41, 6.5, 1.60311),
        (-164.77, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5598299A/numerical-example-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["f_group1"] = None  # this program cannot calculate it
out["f_group2a"] = None  # this program cannot calculate it
print(json.dumps(out))
