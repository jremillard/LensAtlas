"""Endoscope objective that focuses from far to near by moving lenses, 9 elements, 1.123 mm, f/7.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.056  # no value depends on it

POSITIONS = {  # object distance, d7, d9, d10, d13
    1: (20.2, 1.06, 0.17, 0.17, 1.33),
    2: (1.37, 0.15, 1.08, 1.17, 0.34),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.45, 1.88299),  # 1
        (1.312, 0.6067, None),
        (INF, 0.3746, 2.001),
        (INF, 0.6011, None),
        (-4.5141, 0.297, 1.88299),  # 5
        (1.234, 1.0168, 1.43875),
        (-1.435, d7, None),
        (2.5306, 0.7025, 1.497),
        (-2.2042, d9, None),
        (INF, d10, None),  # 10
        (-24.1097, 0.6869, 1.78472),
        (-0.853, 0.351, 1.88299),
        (3.0564, d13, None),
        (2.2523, 0.8899, 1.497),
        (-6.2542, 0.2909, None),  # 15
        (4.6632, 1.2329, 1.43875),
        (-1.45, 0.467, 1.92286),
        (-3.2666, 1.2175, None),
        (INF, 3.2, 1.88299),
        (INF, 0.4, 1.47144),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11662566B2/example-4")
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
