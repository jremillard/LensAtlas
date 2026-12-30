"""Zoom lens, 18 elements, 14.861 to 80.593 mm, f/2 to 3.5. Optiland 0.7.1.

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
DISTANCE = 692.474  # of the object

POSITIONS = {  # d7, d14, d19, d24, d33
    1: (0.433, 46.886, 1.025, 7.021, 37.435),
    2: (3.79, 41.511, 3.588, 6.476, 37.435),
    3: (9.062, 31.854, 10.024, 4.424, 37.435),
    4: (13.681, 22.718, 15.348, 3.618, 37.435),
    5: (15.915, 16.937, 20.107, 2.405, 37.435),
    6: (17.29, 13.015, 24.089, 0.971, 37.435),
}


def rows(d7, d14, d19, d24, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (INF, 2.0, 1.5168),  # 1
        (INF, 2.0, None),
        (60.982, 1.5, 1.80518),
        (31.5, 7.0, 1.6172),
        (180.089, 0.2, None),  # 5
        (34.3, 5.0, 1.62374),
        (125.694, d7, None),
        (64.415, 1.2, 1.74443),
        (18.566, 5.0, None),
        (-438.679, 1.1, 1.744),  # 10
        (39.902, 0.2, None),
        (24.467, 4.8, 1.7552),
        (-130.0, 1.0, 1.74443),
        (24.445, d14, None),
        (59.53, 2.7, 1.49782),  # 15
        (-30.0, 1.0, 1.80518),
        (-54.316, 0.2, None),
        (32.103, 2.8, 1.49782),
        (-148.716, d19, None),
        (240.167, 2.37, 1.80518),  # 20
        (-19.136, 1.0, 1.59319),
        (25.161, 3.1, None),
        (-13.945, 1.0, 1.59319),
        (-308.112, d24, None),
        (-42.0, 2.0, 1.7481),  # 25
        (-28.744, 0.2, None),
        (-78.699, 1.0, 1.80518),
        (28.563, 4.7, 1.49782),
        (-29.514, 0.2, None),
        (73.513, 3.1, 1.49782),  # 30
        (-56.022, 0.2, None),
        (43.932, 4.6, 1.49782),
        (-41.052, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978150A/embodiment-3")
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
