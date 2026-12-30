"""Endoscope objective that focuses from far to near by moving lenses, 9 elements, 1.113 mm, f/9.07. Optiland 0.7.1.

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
    1: (10.4, 1.06, 0.19, 0.17, 1.44),
    2: (1.24, 0.15, 1.1, 1.25, 0.37),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.35, 1.88299),  # 1
        (1.5057, 0.6165, None),
        (INF, 0.35, 2.001),
        (INF, 0.6604, None),
        (-2.4474, 0.4, 1.88299),  # 5
        (1.3641, 0.9738, 1.497),
        (-1.423, d7, None),
        (2.5845, 0.6853, 1.497),
        (-2.3861, d9, None),
        (INF, d10, None),  # 10
        (-15.5744, 0.6185, 1.92286),
        (-1.4252, 0.36, 1.91082),
        (2.3841, d13, None),
        (2.6161, 0.966, 1.43875),
        (-3.1116, 0.1291, None),  # 15
        (4.8811, 1.3804, 1.43875),
        (-1.6182, 0.35, 1.92286),
        (-3.7717, 1.282, None),
        (INF, 3.2, 1.88299),
        (INF, 0.4, 1.47144),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11662566B2/example-3")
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
