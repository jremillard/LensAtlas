"""Endoscope objective that focuses from far to near by moving lenses, 9 elements, 0.994 mm, f/8.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d7, d9, d10, d13
    1: (13.5, 1.31, 0.17, 0.17, 1.43),
    2: (1.75, 0.25, 1.23, 0.86, 0.73),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.35, 1.88299),  # 1
        (1.2496, 0.59, None),
        (INF, 0.3, 2.001),
        (INF, 1.01, None),
        (-9.9601, 0.4, 2.001),  # 5
        (1.7105, 0.88, 1.51742),
        (-1.7105, d7, None),
        (5.4888, 0.68, 1.59522),
        (-2.3793, d9, None),
        (INF, d10, None),  # 10
        (INF, 0.72, 1.89286),
        (-0.9525, 0.25, 1.95375),
        (2.438, d13, None),
        (2.8578, 1.05, 1.43875),
        (-2.8578, 0.1, None),  # 15
        (3.3386, 1.31, 1.43875),
        (-1.9004, 0.35, 1.94595),
        (-4.9136, 1.2409, None),
        (INF, 3.2, 1.88299),
        (INF, 0.4, 1.47144),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11662566B2/example-5")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
