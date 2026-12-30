"""Endoscope objective that focuses from far to near by moving lenses, 9 elements, 1.143 mm, f/9.09. Optiland 0.7.1.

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
    1: (13.5, 1.18, 0.17, 0.17, 1.45),
    2: (1.78, 0.24, 1.1, 0.91, 0.71),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.38, 1.88299),  # 1
        (1.2133, 0.57, None),
        (INF, 0.3, 2.001),
        (INF, 0.68, None),
        (-5.6718, 0.36, 1.91082),  # 5
        (1.5928, 1.02, 1.48749),
        (-1.5928, d7, None),
        (2.6867, 0.72, 1.497),
        (-2.6867, d9, None),
        (INF, d10, None),  # 10
        (INF, 0.69, 1.89286),
        (-1.026, 0.25, 1.95375),
        (2.5839, d13, None),
        (2.7027, 0.93, 1.497),
        (-5.149, 0.13, None),  # 15
        (3.2319, 1.4, 1.43875),
        (-1.8159, 0.35, 1.94595),
        (-4.8192, 1.2757, None),
        (INF, 3.2, 1.88299),
        (INF, 0.4, 1.47144),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11662566B2/example-1")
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
