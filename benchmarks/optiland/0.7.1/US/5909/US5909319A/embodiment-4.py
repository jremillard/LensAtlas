"""Telephoto lens, 15 elements, 200 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d12, d16
    1: (INF, 6.6619, 3.8799, 44.9805),
    2: (479.3032, 16.026, 13.244, 26.2523),
    3: (268.4425, 39.0502, 3.8799, 12.5922),
}


def rows(d8, d12, d16):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (238.742, 2.5, 1.80454),  # 1
        (85.61, 7.0, 1.49782),
        (-198.0, 0.3, None),
        (72.2, 6.0, 1.49782),
        (326.39, 6.5, None),  # 5
        (79.0, 3.1, 1.79631),
        (39.7, 8.8, 1.603),
        (5606.865, d8, None),
        (251.151, 1.8, 1.6172),
        (31.457, 2.8, 1.80411),  # 10
        (37.0, 2.5, 1.80454),
        (65.099, d12, None),
        (-125.0, 1.5, 1.80411),
        (166.0, 4.4, 1.79504),
        (-66.0, 1.7, 1.64),  # 15
        (49.557, d16, None),
        (1040.563, 2.0, 1.68893),
        (66.1, 6.0, 1.62041),
        (-60.023, 46.5, None),
        (-67.7, 2.5, 1.76684),  # 20
        (6038.104, 0.4, None),
        (114.602, 5.0, 1.54814),
        (-146.457, 56.4492, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5909319A/embodiment-4")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
