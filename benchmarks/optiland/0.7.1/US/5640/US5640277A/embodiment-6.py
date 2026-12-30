"""Camera lens, 10 elements, 85 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d17
    1: (INF, 17.5995, 1.0998),
    2: (838.12, 7.1687, 11.5306),
}


def rows(d7, d17):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (54.1623, 3.0, 1.7495),  # 1
        (44.5124, 12.0, 1.6935),
        (303.3092, 0.2, None),
        (41.1365, 6.6, 1.80411),
        (62.6437, 4.0, None),  # 5
        (117.4447, 2.4, 1.71736),
        (29.0175, d7, None),
        (49.1261, 4.9, 1.80454),
        (429.6161, 2.3, None),
        (-72.2781, 2.2, 1.64831),  # 10
        (46.1243, 4.2, None),
        (INF, 3.4, None),
        (-64.7161, 2.0, 1.6727),
        (53.4446, 9.0, 1.86994),
        (-58.3755, 0.2, None),  # 15
        (105.647, 3.4, 1.80411),
        (-269.3714, d17, None),
        (-263.6411, 1.8, 1.77279),
        (-217.5969, 38.1198, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5640277A/embodiment-6")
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
print(json.dumps(out))
