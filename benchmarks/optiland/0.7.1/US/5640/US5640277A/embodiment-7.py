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
    1: (INF, 17.6994, 1.0996),
    2: (836.12, 6.8809, 11.9181),
}


def rows(d6, d16):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (55.2636, 10.6, 1.603),  # 1
        (384.9799, 0.2, None),
        (41.2922, 7.8, 1.80411),
        (69.1722, 4.8, None),
        (104.8255, 2.4, 1.71736),  # 5
        (28.3235, d6, None),
        (46.1595, 5.0, 1.80454),
        (221.8871, 2.3, None),
        (-85.5016, 2.2, 1.64831),
        (43.6253, 4.0, None),  # 10
        (INF, 3.4, None),
        (-52.057, 2.0, 1.6727),
        (66.5098, 9.0, 1.86994),
        (-57.0184, 0.2, None),
        (92.9245, 4.0, 1.78797),  # 15
        (-197.5026, d16, None),
        (-298.8146, 2.0, 1.77279),
        (-229.8009, 38.1197, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5640277A/embodiment-7")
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
