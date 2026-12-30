"""Remote focusing system of a laser scanning microscope, optical system 10a. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 1.04  # um
STOP = 34
EPD = 0.14  # no value depends on it

POSITIONS = {  # object distance, d67
    1: (0.58248, 0.0),
    2: (0.3, 0.3),
    3: (-0.03317, 0.6),
}


def rows(d67):
    """Surfaces 1 to 67: radius, thickness, index."""
    return [
        (INF, 0.17, 1.51226),  # 1
        (INF, 1.7293, 1.32576),
        (INF, 1.15, 1.44999),
        (-5.9903, 5.7088, 1.75484),
        (-6.8605, 0.477, None),  # 5
        (-36.5263, 3.6, 1.5601),
        (-13.6341, 1.1825, None),
        (24.2042, 4.0, 1.48987),
        (126.6562, 1.9, 1.65413),
        (15.1716, 9.0, 1.43328),  # 10
        (-17.894, 0.5919, None),
        (43.9925, 1.9, 1.65413),
        (13.7154, 9.6635, 1.43327),
        (-12.6287, 1.9, 1.7247),
        (-21.88, 0.27, None),  # 15
        (10.9415, 10.0246, 1.48987),
        (35.2043, 2.1621, 1.7247),
        (6.0773, 5.7728, None),
        (-8.0008, 2.2, 1.59791),
        (-15.3052, 8.2967, None),  # 20
        (-18.6412, 2.8, 1.65413),
        (-12.2826, 6.3468, None),
        (INF, 25.7068, None),
        (110.6634, 4.77, 1.47883),
        (-247.3168, 3.87, None),  # 25
        (73.674, 3.6, 1.47883),
        (34.7035, 96.8048, None),
        (140.8427, 8.7, 1.43328),
        (-262.0466, 0.75, None),
        (240.2306, 5.55, 1.7247),  # 30
        (140.8523, 0.036, 1.5505),
        (140.8523, 15.12, 1.43328),
        (-425.016, 114.9186, None),
        (INF, 114.9186, None),
        (-181.4461, 15.12, 1.43328),  # 35
        (-165.2374, 0.036, 1.5505),
        (-165.2374, 5.55, 1.7247),
        (-262.0968, 0.75, None),
        (1074.0239, 8.7, 1.43328),
        (-79.7588, 96.8048, None),  # 40
        (-29.26, 3.6, 1.47883),
        (-42.7144, 3.87, None),
        (213.2307, 4.77, 1.47883),
        (-100.7479, 30.8636, None),
        (INF, 6.3468, None),  # 45
        (12.2826, 2.8, 1.65413),
        (18.6412, 8.2967, None),
        (15.3052, 2.2, 1.59791),
        (8.0008, 5.7728, None),
        (-6.0773, 2.1621, 1.7247),  # 50
        (-35.2043, 10.0246, 1.48987),
        (-10.9415, 0.27, None),
        (21.88, 1.9, 1.7247),
        (12.6287, 9.6635, 1.43327),
        (-13.7154, 1.9, 1.65413),  # 55
        (-43.9925, 0.5919, None),
        (17.894, 9.0, 1.43328),
        (-15.1716, 1.9, 1.65413),
        (-126.6562, 4.0, 1.48987),
        (-24.2042, 1.1825, None),  # 60
        (13.6341, 3.6, 1.5601),
        (36.5263, 0.477, None),
        (6.8605, 5.7088, 1.75484),
        (5.9903, 1.15, 1.44999),
        (INF, 1.7293, 1.32576),  # 65
        (INF, 0.17, 1.51226),
        (INF, d67, 1.34855),  # 67
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10890743B2/optical-system-10a")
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


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
