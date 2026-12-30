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

POSITIONS = {  # object distance, d3, d7, d16
    1: (INF, 0.7516, 16.998, 38.19859),
    2: (2515.9, 1.4575, 12.7627, 41.72799),
    3: (732.15, 3.0041, 3.4835, 49.46069),
}


def rows(d3, d7, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (57.4021, 12.4, 1.6935),  # 1
        (-900.4057, 3.0, 1.75692),
        (363.1686, d3, None),
        (42.5483, 5.2, 1.80411),
        (70.2957, 4.5, None),  # 5
        (106.0933, 2.4, 1.71736),
        (31.1235, d7, None),
        (41.8779, 4.0, 1.80454),
        (107.7349, 2.8, None),
        (-78.9278, 2.2, 1.64831),  # 10
        (40.555, 7.6, None),
        (-89.3558, 2.0, 1.6727),
        (46.452, 10.9, 1.86994),
        (-58.3778, 0.2, None),
        (73.6735, 4.7, 1.78797),  # 15
        (542.5546, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5627686A/embodiment-2")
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
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
