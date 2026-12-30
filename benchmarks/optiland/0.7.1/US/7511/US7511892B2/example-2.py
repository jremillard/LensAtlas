"""Magnifying endoscope objective, 13 elements, up to 2.92 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.06  # no value depends on it

POSITIONS = {  # object distance, d13, d16, d18
    1: (15.0, 0.23, 0.05, 3.35),
    2: (1.33, 0.23, 0.92, 2.49),
    3: (0.02, 3.19, 0.22, 0.22),
}


def rows(d13, d16, d18):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (INF, 0.3, 1.88814),  # 1
        (0.9665, 0.568, None),
        (INF, 0.48, 1.51564),
        (INF, 0.214, None),
        (-5.91, 0.808, 1.48915),  # 5
        (-1.307, 0.02, None),
        (-1.6595, 0.88, 1.48915),
        (-1.0864, 0.269, 1.85504),
        (-1.5285, 0.016, None),
        (4.2597, 0.645, 1.48915),  # 10
        (-1.428, 0.2, 2.01169),
        (-2.1072, 0.06, None),
        (INF, d13, None),
        (-1.7184, 0.16, 1.6052),
        (2.1085, 0.768, 1.59667),  # 15
        (-1.7891, d16, None),
        (-10.6213, 0.2, 1.56606),
        (2.1389, d18, None),
        (3.6629, 1.003, 1.49846),
        (-7.965, 0.047, None),  # 20
        (3.4408, 0.507, 1.48915),
        (7.1498, 0.042, None),
        (2.9775, 1.209, 1.48915),
        (-7.0513, 0.199, None),
        (-4.0321, 0.327, 1.93429),  # 25
        (5.1945, 0.56, None),
        (INF, 0.31, 1.52498),
        (INF, 0.781, None),
        (INF, 1.2, 1.50801),
        (INF, 0.0, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7511892B2/example-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
