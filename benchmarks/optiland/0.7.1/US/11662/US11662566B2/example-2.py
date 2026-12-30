"""Endoscope objective that focuses from far to near by moving lenses, 9 elements, 1.136 mm, f/9.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.057  # no value depends on it

POSITIONS = {  # object distance, d7, d9, d10, d13
    1: (18.95, 1.05, 0.17, 0.17, 1.37),
    2: (1.93, 0.15, 1.07, 0.92, 0.62),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.35, 1.88299),  # 1
        (1.4691, 0.59, None),
        (INF, 0.3, 2.001),
        (INF, 0.66, None),
        (-3.6492, 0.39, 1.88299),  # 5
        (1.2133, 1.07, 1.497),
        (-1.5391, d7, None),
        (3.1244, 0.69, 1.497),
        (-2.1743, d9, None),
        (INF, d10, None),  # 10
        (INF, 0.64, 1.92286),
        (-1.3023, 0.25, 1.95375),
        (2.2754, d13, None),
        (2.7824, 1.23, 1.43875),
        (-3.5051, 0.1, None),  # 15
        (2.9348, 1.31, 1.43875),
        (-1.9932, 0.35, 1.92286),
        (-6.1308, 1.2426, None),
        (INF, 3.2, 1.88299),
        (INF, 0.4, 1.47144),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11662566B2/example-2")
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
