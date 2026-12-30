"""Macro lens with image stabilizer, magnification 0 to -1, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d23
    1: (INF, 2.5, 42.20427),
    2: (148.58, 42.176, 42.15677),
}


def rows(d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (68.45, 4.5, 1.6968),  # 1
        (-656.97, 0.2, None),
        (37.35, 3.5, 1.7859),
        (70.62, 0.3, None),
        (39.68, 3.5, 1.7859),  # 5
        (67.52, 1.2, None),
        (121.84, 1.8, 1.80518),
        (24.87, 16.0, None),
        (-34.06, 1.8, 1.69895),
        (-78.7, 3.5, 1.8061),  # 10
        (-39.02, 0.2, None),
        (351.98, 2.5, 1.7859),
        (-98.37, d13, None),
        (-1272.56, 3.5, 1.80518),
        (-29.07, 1.5, 1.7725),  # 15
        (34.98, 3.5, None),
        (-77.45, 1.5, 1.6516),
        (77.58, 2.5, None),
        (66.06, 4.5, 1.6968),
        (-91.9, 0.2, None),  # 20
        (66.51, 1.8, 1.80518),
        (31.53, 6.5, 1.60311),
        (-199.11, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5598299A/numerical-example-1")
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
