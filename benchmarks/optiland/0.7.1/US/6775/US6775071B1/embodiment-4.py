"""Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

POSITIONS = {  # d1, d7, d15, d21, d33, d37
    1: (38.765, 117.344, 3.0, 2.614, 21.66, -0.0001104905),
    2: (44.451, 81.41, 34.932, 3.787, 18.803, 9.83533e-05),
    3: (53.283, 52.958, 56.369, 5.228, 15.544, 0.0001541599),
}


def rows(d1, d7, d15, d21, d33, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (107.856, 7.337, 1.48915),
        (-119.7849, 3.971, None),
        (454.1088, 7.857, 1.61639),
        (49.9355, 12.309, None),  # 5
        (64.2291, 6.018, 1.43985),
        (300.8668, d7, None),
        (126.3256, 6.0, 1.61639),
        (56.4062, 6.775, None),
        (81.4055, 8.793, 1.43985),  # 10
        (-83.1434, 1.494, None),
        (-63.8486, 7.0, 1.61639),
        (-133.7944, 15.757, None),
        (330.3809, 7.64, 1.43985),
        (-69.3107, d15, None),  # 15
        (40.1299, 4.652, 1.69417),
        (187.3566, 0.3, None),
        (24.6796, 9.359, 1.72538),
        (20.3802, 1.377, None),
        (39.2697, 2.0, 1.72538),  # 20
        (16.0804, d21, None),
        (INF, 3.575, None),
        (-30.0984, 2.0, 1.61669),
        (23.9795, 8.757, 1.48915),
        (-18.9682, 3.837, None),  # 25
        (-14.1963, 0.817, 1.61639),
        (101.4717, 4.565, None),
        (1012.5847, 8.419, 1.43985),
        (-18.1103, 0.629, None),
        (69.9749, 4.88, 1.43985),  # 30
        (-123.8898, 0.928, None),
        (61.1846, 4.997, 1.43985),
        (-136.6736, d33, None),
        (INF, 33.0, 1.61173),
        (INF, 13.2, 1.51825),  # 35
        (INF, 0.5, None),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6775071B1/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
out["image"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
print(json.dumps(out))
