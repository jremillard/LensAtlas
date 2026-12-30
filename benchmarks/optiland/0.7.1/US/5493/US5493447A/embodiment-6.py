"""Zoom lens, 10 elements, 39 to 107 mm, f/4.4 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d12, d18
    1: (2.8416, 5.3485, 13.555, 9.9222),
    2: (12.8848, 2.7058, 6.1545, 27.536),
    3: (19.3321, 1.0051, 1.4079, 46.8552),
}


def rows(d3, d6, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (25.5562, 1.3, 1.80518),  # 1
        (18.1629, 3.0, 1.62041),
        (79.5064, d3, None),
        (-22.1277, 1.0, 1.77279),
        (12.4827, 2.5, 1.75692),  # 5
        (10327.071, d6, None),
        (INF, 1.0, None),
        (84.0662, 2.0, 1.58913),
        (-33.9478, 0.1, None),
        (48.8731, 3.0, 1.5186),  # 10
        (-11.3722, 1.0, 1.78472),
        (-19.5932, d12, None),
        (-40.2371, 2.6, 1.78472),
        (-19.7127, 1.3, None),
        (-28.3502, 1.3, 1.713),  # 15
        (-115.0414, 4.0, None),
        (-14.6652, 1.2, 1.713),
        (-92.2345, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5493447A/embodiment-6")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
