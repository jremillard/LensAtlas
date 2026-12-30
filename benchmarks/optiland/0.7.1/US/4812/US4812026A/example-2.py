"""Telephoto lens, 9 elements, 100 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d11, d14, d16
    1: (INF, 1.76, 14.37, 20.353171),
    2: (624.624905, 6.05, 14.37, 16.04709),
    3: (620.403418, 5.59, 10.54, 20.324256),
}


def rows(d11, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (18.539, 5.01, 1.497),  # 1
        (666.381, 0.34, None),
        (22.968, 2.73, 1.497),
        (43.289, 4.4, None),
        (-90.062, 1.02, 1.79952),  # 5
        (13.29, 0.22, None),
        (11.858, 3.69, 1.497),
        (-259.715, 5.95, None),
        (17.351, 3.44, 1.58144),
        (-10.097, 0.96, 1.7725),  # 10
        (52.531, d11, None),
        (-5892.525, 1.53, 1.834),
        (-12.608, 0.66, 1.7725),
        (14.221, d14, None),
        (20.986, 1.56, 1.56138),  # 15
        (40.693, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4812026A/example-2")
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
out["m_2"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
