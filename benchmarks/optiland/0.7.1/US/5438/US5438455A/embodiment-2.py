"""Camera lens, 10 elements, 490 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d19
    1: (INF, 7.7131, 13.0823, 115.204936),
    2: (4617.3006, 15.1604, 5.635, 115.204584),
}


def rows(d9, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (157.931, 18.4, 1.49782),  # 1
        (-483.797, 0.5, None),
        (153.844, 14.5, 1.49782),
        (-2187.02, 4.1, None),
        (-583.446, 5.8, 1.7495),  # 5
        (315.144, 57.9, None),
        (114.678, 4.7, 1.6968),
        (51.327, 15.0, 1.59319),
        (231.972, d9, None),
        (-1017.171, 3.7, 1.77279),  # 10
        (112.771, 10.0, None),
        (-323.225, 6.5, 1.84666),
        (-75.897, 3.3, 1.6935),
        (159.335, d14, None),
        (612.718, 7.6, 1.49782),  # 15
        (-75.056, 4.0, 1.68893),
        (-104.451, 88.7, None),
        (INF, 2.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5438455A/embodiment-2")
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
    return value(lens.paraxial.f2())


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
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
