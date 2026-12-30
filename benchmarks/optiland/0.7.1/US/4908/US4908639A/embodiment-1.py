"""Telephoto lens, 6 elements, 105 mm, f/2. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d2, d6, d12
    1: (INF, 5.0, 30.0, 52.774316),
    2: (3100.497, 5.0, 25.2089, 57.565286),
    3: (3100.497, 5.2, 25.3702, 57.204029),
    4: (3100.497, 4.9, 25.1293, 57.744924),
}


def rows(d2, d6, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (48.0, 10.0, 1.670249),  # 1
        (446.083, d2, None),
        (38.635, 7.5, 1.6935),
        (66.09, 2.5, None),
        (255.958, 3.0, 1.68893),  # 5
        (26.161, d6, None),
        (-31.507, 3.0, 1.71736),
        (-111.66, 4.0, None),
        (-94.587, 4.8, 1.76684),
        (-40.03, 0.2, None),  # 10
        (112.887, 4.8, 1.796681),
        (-157.361, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4908639A/embodiment-1")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
