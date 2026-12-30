"""Zoom lens, 18 elements, 14.85 to 84.638 mm, f/2.1 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.74  # no value depends on it
DISTANCE = 692.785  # of the object

POSITIONS = {  # d7, d14, d19, d26, d33
    1: (0.603, 47.458, 2.702, 9.038, 37.651),
    2: (4.016, 41.953, 5.358, 8.474, 37.651),
    3: (10.09, 31.07, 11.465, 7.175, 37.651),
    4: (12.517, 26.145, 14.638, 6.501, 37.651),
    5: (16.832, 16.044, 21.986, 4.939, 37.651),
    6: (18.729, 10.918, 25.692, 4.462, 37.651),
}


def rows(d7, d14, d19, d26, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (INF, 2.0, 1.5168),  # 1
        (INF, 2.0, None),
        (84.814, 1.5, 1.80518),
        (39.2, 6.5, 1.6935),
        (748.606, 0.2, None),  # 5
        (35.137, 4.5, 1.67025),
        (83.916, d7, None),
        (44.392, 1.2, 1.7481),
        (17.758, 5.3, None),
        (-82.037, 1.1, 1.7481),  # 10
        (39.416, 0.2, None),
        (34.034, 5.0, 1.80518),
        (-60.0, 1.0, 1.77279),
        (41.859, d14, None),
        (85.366, 2.7, 1.49782),  # 15
        (-26.0, 1.0, 1.80518),
        (-48.227, 0.2, None),
        (35.693, 2.6, 1.49782),
        (-82.623, d19, None),
        (-50.0, 1.0, 1.74443),  # 20
        (57.434, 2.0, None),
        (125.0, 3.0, 1.80518),
        (-19.0, 1.0, 1.62374),
        (57.239, 3.0, None),
        (-17.204, 1.0, 1.74443),  # 25
        (-34.743, d26, None),
        (-78.979, 3.5, 1.79668),
        (-25.637, 0.2, None),
        (3160.273, 5.5, 1.49782),
        (-17.5, 1.0, 1.80518),  # 30
        (-42.177, 0.2, None),
        (41.171, 4.0, 1.49782),
        (-59.84, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978150A/embodiment-13")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
table = rows(*POSITIONS[4])
lens = build(table, distance=DISTANCE)
out["m_4"] = abs(magnification(lens))
table = rows(*POSITIONS[5])
lens = build(table, distance=DISTANCE)
out["m_5"] = abs(magnification(lens))
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_6"] = abs(magnification(lens))
print(json.dumps(out))
