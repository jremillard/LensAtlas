"""Camera lens, 7 elements, 148.5 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d10
    1: (INF, 9.94, 23.6),
    2: (6011.1, 12.82, 20.72),
    3: (1200.0, 26.13, 7.41),
}


def rows(d8, d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (157.404, 6.76, 1.48749),  # 1
        (-1048.97, 0.2, None),
        (52.415, 9.02, 1.618),
        (148.669, 0.2, None),
        (37.58, 8.39, 1.618),  # 5
        (91.419, 0.37, None),
        (103.346, 3.45, 1.64769),
        (26.573, d8, None),
        (325.255, 2.58, 1.48749),
        (52.224, d10, None),  # 10
        (-56.984, 10.0, 1.59778),
        (-58.361, 16.7, None),
        (76.873, 5.63, 1.48749),
        (2882.299, 62.003741, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317275B1/embodiment-4")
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
