"""Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 3. Optiland 0.7.1.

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

POSITIONS = {  # d1, d7, d15, d22, d37
    1: (50.134, 107.947, 3.0, 3.638, 0.002982071),
    2: (38.319, 77.883, 42.757, 5.759, 0.003438885),
    3: (43.946, 43.657, 69.242, 7.874, 0.003612297),
}


def rows(d1, d7, d15, d22, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (67.5689, 7.816, 1.48915),
        (-335.3716, 0.3, None),
        (140.638, 6.025, 1.61639),
        (45.2535, 8.81, None),  # 5
        (57.6476, 11.963, 1.43985),
        (109.013, d7, None),
        (140.905, 6.209, 1.61639),
        (59.1517, 5.421, None),
        (89.7738, 7.46, 1.43985),  # 10
        (-74.4487, 1.335, None),
        (-57.6329, 7.0, 1.61639),
        (-145.4391, 15.344, None),
        (312.0611, 8.089, 1.43985),
        (-66.7614, d15, None),  # 15
        (42.2336, 4.331, 1.69417),
        (254.0344, 0.3, None),
        (24.164, 9.326, 1.72538),
        (20.0169, 1.206, None),
        (36.3821, 2.0, 1.72538),  # 20
        (16.7574, 2.601, None),
        (INF, d22, None),
        (-26.7471, 2.03, 1.61669),
        (24.0157, 5.463, 1.48915),
        (-17.659, 4.328, None),  # 25
        (-13.4729, 1.058, 1.61639),
        (93.0104, 4.726, None),
        (913.0291, 8.54, 1.43985),
        (-17.8834, 0.3, None),
        (81.9603, 6.985, 1.43985),  # 30
        (-64.2115, 3.523, None),
        (60.0466, 6.11, 1.43985),
        (-318.5459, 19.314, None),
        (INF, 33.0, 1.61173),
        (INF, 13.2, 1.51825),  # 35
        (INF, 0.5, None),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6775071B1/embodiment-3")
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
