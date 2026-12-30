"""Magnifying endoscope objective, 12 elements, up to 3 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.058  # no value depends on it

POSITIONS = {  # object distance, d13, d16, d18
    1: (15.55, 0.07, 0.02, 3.58),
    2: (1.5, 0.07, 2.1, 1.51),
    3: (0.02, 3.18, 0.3, 0.22),
}


def rows(d13, d16, d18):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (INF, 0.28, 1.88814),  # 1
        (0.8023, 0.568, None),
        (INF, 0.482, 1.51564),
        (INF, 0.097, None),
        (-4.8631, 0.713, 1.48915),  # 5
        (-1.1167, 0.02, None),
        (-1.4293, 0.88, 1.48915),
        (-1.1493, 0.269, 1.85504),
        (-1.6087, 0.016, None),
        (4.1584, 0.805, 1.48915),  # 10
        (-1.2835, 0.2, 2.01169),
        (-1.8713, 0.16, None),
        (INF, d13, None),
        (-4.2096, 0.16, 1.6052),
        (1.3676, 0.73, 1.59667),  # 15
        (-8.0776, d16, None),
        (48.2526, 0.2, 1.56606),
        (2.7107, d18, None),
        (4.6936, 0.997, 1.49846),
        (-5.7816, 0.04, None),  # 20
        (2.6061, 1.658, 1.48915),
        (-6.0493, 0.22, None),
        (-4.2191, 0.327, 1.93429),
        (7.3794, 1.06, None),
        (INF, 0.6, 1.51825),  # 25
        (INF, 0.231, None),
        (INF, 0.8, 1.50801),
        (INF, 0.0, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7511892B2/example-1")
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
