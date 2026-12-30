"""Zoom lens, 8 elements, 29 to 77.2 mm, f/4.7 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d8, d16
    1: (36.41, 47.479334),
    2: (10.88, 71.564623),
    3: (2.7, 92.099139),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (150.747, 3.37, 1.57501),  # 1
        (-1330.318, 0.1, None),
        (71.491, 1.8, 1.8061),
        (19.643, 7.0, None),
        (842.201, 1.6, 1.51633),  # 5
        (32.791, 3.45, None),
        (28.429, 3.46, 1.78472),
        (56.927, d8, None),
        (40.976, 3.5, 1.62299),
        (-72.11, 0.1, None),  # 10
        (19.702, 4.0, 1.53172),
        (92.495, 0.97, None),
        (-95.389, 7.0, 1.71736),
        (18.371, 3.92, None),
        (152.827, 3.5, 1.51633),  # 15
        (-27.405, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6078435A/embodiment-1")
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
