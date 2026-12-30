"""Telephoto lens, 16 elements, 135 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d16, d18, d19, d21, d26
    1: (INF, 3.44, 29.99, 0.99, 1.3, 20.91, 25.09),
    2: (331.59, 18.57, 14.85, 0.99, 1.3, 10.15, 35.84),
    3: (202.69, 32.43, 1.0, 0.99, 1.3, 0.99, 45.0),
}


def rows(d11, d16, d18, d19, d21, d26):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (211.789, 7.87, 1.48749),  # 1
        (-69.054, 3.69, None),
        (-59.507, 1.8, 1.801),
        (268.607, 1.0, None),
        (118.029, 7.52, 1.497),  # 5
        (-81.79, 0.49, None),
        (108.264, 3.82, 1.71736),
        (36766.973, 0.5, None),
        (56.536, 1.65, 1.834),
        (34.096, 8.77, 1.48749),  # 10
        (609.617, d11, None),
        (-223.964, 1.49, 1.7725),
        (58.252, 4.87, None),
        (-117.38, 2.2, 1.6516),
        (57.743, 4.84, 1.84666),  # 15
        (-1008.969, d16, None),
        (-973.22, 2.74, 1.63854),
        (-112.404, d18, None),
        (INF, d19, None),
        (-602.59, 1.49, 1.53172),  # 20
        (180.195, d21, None),
        (46.644, 6.25, 1.72916),
        (-260.864, 0.27, None),
        (46.599, 7.76, 1.497),
        (-49.232, 1.65, 1.56732),  # 25
        (24.734, d26, None),
        (-37.691, 1.6, 1.60342),
        (-71.648, 0.25, None),
        (41.962, 3.09, 1.72916),
        (56.928, 46.35, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9134515B2/embodiment-7")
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
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
