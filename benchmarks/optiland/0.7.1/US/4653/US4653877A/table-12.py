"""Telephoto lens with focusing converter 1.6x, 480 mm, f/3.2. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d21, d32
    1: (INF, 30.45, 47.542),
    2: (19615.466, 38.344, 39.648),
}


def rows(d21, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (443.373, 14.5, 1.49782),  # 1
        (-745.663, 0.5, None),
        (235.41, 21.0, 1.49782),
        (-599.816, 6.85, None),
        (-527.848, 6.0, 1.7495),  # 5
        (473.787, 1.7, None),
        (176.9, 15.0, 1.49782),
        (558.189, 102.701, None),
        (749.672, 8.0, 1.79504),
        (-189.496, 3.65, 1.51454),  # 10
        (125.271, 12.0, None),
        (-148.765, 4.8, 1.4645),
        (97.985, 28.388, None),
        (-1754.216, 1.5, 1.68893),
        (110.0, 7.75, 1.6935),  # 15
        (-317.94, 2.0, None),
        (169.454, 2.4, 1.69895),
        (113.525, 8.0, 1.6968),
        (-254.06, 31.504, None),
        (INF, 2.0, 1.5168),  # 20
        (INF, d21, None),
        (61.26, 1.3, 1.84042),
        (35.462, 5.0, 1.54814),
        (-66.991, 3.0, None),
        (-48.242, 1.5, 1.84042),  # 25
        (50.0, 4.5, 1.59507),
        (-53.92, 2.0, None),
        (-75.319, 1.5, 1.84042),
        (50.0, 5.5, 1.61293),
        (-34.509, 0.2, None),  # 30
        (-46.749, 1.8, 1.84042),
        (1310.653, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4653877A/table-12")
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
out["f_converter"] = focal_length(build(table[21:32]))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_near"] = magnification(lens)
print(json.dumps(out))
