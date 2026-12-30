"""Camera lens, 9 elements, 85 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d16
    1: (INF, 18.298, 1.098),
    2: (832.61, 7.169, 12.227),
}


def rows(d6, d16):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (55.984, 10.6, 1.603),  # 1
        (404.122, 0.2, None),
        (41.018, 7.9, 1.80411),
        (70.927, 4.8, None),
        (105.324, 2.4, 1.71736),  # 5
        (27.947, d6, None),
        (48.41, 5.0, 1.80454),
        (238.0767, 2.3, None),
        (-79.238, 2.2, 1.64831),
        (45.331, 4.0, None),  # 10
        (INF, 3.4, None),
        (-53.764, 2.0, 1.6727),
        (63.939, 9.0, 1.86994),
        (-58.112, 0.2, None),
        (96.39, 3.6, 1.78797),  # 15
        (-174.7209, d16, None),
        (-295.508, 2.0, 1.77279),
        (-214.278, 38.1155, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5640277A/embodiment-3")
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
