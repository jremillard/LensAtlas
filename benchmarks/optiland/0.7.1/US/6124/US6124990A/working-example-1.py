"""Macro lens, 12 elements, 18.5 to 115.17 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.93  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d22
    1: (INF, 4.5872, 0.12323, 13.947),
    2: (47.5203, 2.53692, 13.43017, 13.94679),
    3: (29.7697, 2.39567, 26.38398, 13.94655),
}


def rows(d6, d12, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (25.8971, 1.02, 1.7859),  # 1
        (-367.6468, 0.98, None),
        (10.1979, 1.1, 1.7859),
        (10.2311, 0.79, None),
        (9.3087, 1.06, 1.84666),  # 5
        (6.8374, d6, None),
        (INF, 1.2, None),
        (-7.0009, 1.2, 1.69895),
        (29.0449, 1.74, 1.8061),
        (-11.9486, 0.1, None),  # 10
        (-1929.2922, 1.15, 1.7859),
        (-14.5691, d12, None),
        (-38.3183, 1.0, 1.6516),
        (129.8027, 0.55, None),
        (-17.8477, 1.0, 1.7725),  # 15
        (28.0, 1.1, 1.84666),
        (31.7811, 1.0, None),
        (-63.1429, 1.0, 1.84666),
        (29.1006, 2.4, 1.7859),
        (-13.9472, 0.1, None),  # 20
        (18.7845, 2.16, 1.6968),
        (-48.339, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6124990A/working-example-1")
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
out["fg1"] = focal_length(build(table[0:6]))
out["fg2"] = focal_length(build(table[7:12]))
out["fgL"] = focal_length(build(table[12:22]))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
