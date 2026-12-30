"""Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 28
EPD = 1.0  # no value depends on it
DISTANCE = 51.0  # of the object

POSITIONS = {  # d5, d11, d21, d28, d40, d44
    1: (193.324, 3.0, 3.16, 20.516, 11.289, 0.003270238),
    2: (142.895, 43.66, 6.077, 27.628, 11.032, 0.002278478),
    3: (90.403, 80.93, 8.978, 34.649, 16.33, 0.004126502),
}


def rows(d5, d11, d21, d28, d40, d44):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (INF, 9.26, 1.51825),  # 1
        (INF, 2.74, None),
        (INF, 35.0, None),
        (INF, 60.0, 1.51825),
        (INF, d5, None),  # 5
        (-218.393, 11.966, 1.48915),
        (-59.981, 0.724, None),
        (-58.074, 8.0, 1.61639),
        (-192.015, 0.3, None),
        (453.258, 11.399, 1.43985),  # 10
        (-95.008, d11, None),
        (111.24, 6.982, 1.61639),
        (49.021, 0.808, None),
        (52.125, 6.307, 1.43985),
        (-602.409, 3.345, None),  # 15
        (-51.702, 7.0, 1.61639),
        (-123.131, 0.3, None),
        (-267.367, 5.244, 1.43985),
        (-59.23, 0.3, None),
        (62.89, 5.562, 1.43985),  # 20
        (208.855, d21, None),
        (109.67, 4.56, 1.67765),
        (-261.555, 4.236, None),
        (27.656, 9.66, 1.83945),
        (22.416, 3.719, None),  # 25
        (591.785, 2.0, 1.83945),
        (32.027, 2.504, None),
        (INF, d28, None),
        (235.972, 3.058, 1.61639),
        (39.062, 3.236, None),  # 30
        (-23.495, 6.117, 1.43985),
        (-17.821, 0.3, None),
        (-18.08, 4.802, 1.61639),
        (-31.126, 0.3, None),
        (-67.557, 4.329, 1.43985),  # 35
        (-32.513, 0.3, None),
        (81.623, 4.159, 1.43985),
        (-357.038, 0.484, None),
        (34.763, 5.0, 1.43985),
        (244.02, d40, None),  # 40
        (INF, 33.0, 1.61173),
        (INF, 13.2, 1.51825),
        (INF, 0.5, None),
        (INF, d44, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6775071B1/embodiment-8")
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
