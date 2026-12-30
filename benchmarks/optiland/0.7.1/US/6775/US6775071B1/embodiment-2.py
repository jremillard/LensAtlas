"""Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 2. Optiland 0.7.1.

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

POSITIONS = {  # d1, d7, d15, d22, d33, d37
    1: (43.904, 110.381, 3.089, 3.559, 20.639, 0.0009601315),
    2: (39.311, 79.183, 38.88, 5.25, 18.949, 0.0006189355),
    3: (43.788, 50.95, 62.637, 7.195, 17.003, 0.001642075),
}


def rows(d1, d7, d15, d22, d33, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (172.4277, 6.648, 1.48915),
        (-112.2625, 7.313, None),
        (1492.6672, 7.985, 1.61639),
        (62.4069, 12.125, None),  # 5
        (79.8565, 9.415, 1.43985),
        (-1585.7009, d7, None),
        (151.8708, 6.0, 1.61639),
        (64.4718, 5.384, None),
        (86.7203, 8.163, 1.43985),  # 10
        (-80.8037, 1.049, None),
        (-68.7719, 6.41, 1.61639),
        (-178.727, 16.603, None),
        (219.0646, 6.722, 1.43985),
        (-81.1984, d15, None),  # 15
        (40.1465, 4.375, 1.69417),
        (229.4681, 0.3, None),
        (24.8118, 9.366, 1.72538),
        (21.1952, 1.169, None),
        (40.9998, 2.0, 1.72538),  # 20
        (15.9793, 2.555, None),
        (INF, d22, None),
        (-29.1565, 2.0, 1.61669),
        (23.6864, 7.373, 1.48915),
        (-18.0561, 3.435, None),  # 25
        (-13.7966, 1.355, 1.61639),
        (84.7189, 4.778, None),
        (547.3608, 8.544, 1.43985),
        (-18.0837, 0.3, None),
        (70.0296, 5.063, 1.43985),  # 30
        (-93.9274, 0.388, None),
        (58.372, 4.869, 1.43985),
        (-203.9907, d33, None),
        (INF, 33.0, 1.61173),
        (INF, 13.2, 1.51825),  # 35
        (INF, 0.5, None),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6775071B1/embodiment-2")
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
