"""Zoom lens, 12 elements, 98 to 231.6 mm, f/8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d5, d12, d21
    1: (671.688313, 2.34, 58.34, 156.6865),
    2: (651.928765, 20.84, 39.84, 177.6484),
    3: (628.907669, 37.84, 22.84, 200.1754),
    4: (611.2407, 56.34, 4.34, 217.1041),
}


def rows(d5, d12, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (128.824, 2.6, 1.72825),  # 1
        (67.312, 13.5, 1.49782),
        (358.439, 0.1, None),
        (92.232, 8.5, 1.6935),
        (930.892, d5, None),  # 5
        (548.706, 1.6, 1.59319),
        (27.06, 7.0, None),
        (-440.63, 4.5, 1.71736),
        (-87.885, 1.6, 1.59319),
        (49.352, 2.0, None),  # 10
        (38.065, 5.2, 1.717),
        (119.535, d12, None),
        (64.566, 3.0, 1.49782),
        (INF, 0.1, None),
        (36.401, 7.7, 1.49782),  # 15
        (55.012, 11.4, None),
        (101.943, 1.5, 1.79631),
        (37.651, 10.4, None),
        (65.962, 8.6, 1.5168),
        (-29.015, 5.6, 1.744),  # 20
        (-65.239, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4709997A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
out["m_1"] = magnification(lens)
out["f_g1"] = focal_length(build(table[0:5]))
out["f_g2"] = focal_length(build(table[5:12]))
out["f_g3"] = focal_length(build(table[12:21]))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
