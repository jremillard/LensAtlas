"""Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 1. Optiland 0.7.1.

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
    1: (39.88, 109.204, 3.0, 3.552, 21.051, -0.000233083),
    2: (37.812, 77.238, 37.903, 4.754, 18.98, -0.0006431208),
    3: (44.358, 48.939, 60.723, 6.263, 16.405, -0.0003185173),
}


def rows(d1, d7, d15, d22, d33, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (189.5313, 7.308, 1.48915),
        (-117.0877, 10.588, None),
        (-6124.8097, 6.91, 1.61639),
        (67.5133, 12.028, None),  # 5
        (88.2299, 8.685, 1.43985),
        (-425.3119, d7, None),
        (148.1127, 6.0, 1.61639),
        (64.7754, 5.355, None),
        (88.2208, 8.016, 1.43985),  # 10
        (-81.9368, 1.062, None),
        (-69.6148, 7.0, 1.61639),
        (-171.6506, 17.627, None),
        (210.1703, 6.814, 1.43985),
        (-82.3361, d15, None),  # 15
        (40.6305, 4.323, 1.69417),
        (250.0598, 0.3, None),
        (25.0517, 9.36, 1.72538),
        (21.5375, 1.156, None),
        (41.2143, 2.0, 1.72538),  # 20
        (15.8016, 2.56, None),
        (INF, d22, None),
        (-29.2488, 2.0, 1.61669),
        (23.4936, 7.647, 1.48915),
        (-17.8845, 3.043, None),  # 25
        (-13.7038, 1.417, 1.61639),
        (89.8893, 4.829, None),
        (707.1568, 8.564, 1.43985),
        (-18.1649, 0.325, None),
        (69.4722, 5.111, 1.43985),  # 30
        (-90.8646, 0.3, None),
        (62.9985, 4.778, 1.43985),
        (-179.4454, d33, None),
        (INF, 33.0, 1.61173),
        (INF, 13.2, 1.51825),  # 35
        (INF, 0.5, None),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6775071B1/embodiment-1")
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
