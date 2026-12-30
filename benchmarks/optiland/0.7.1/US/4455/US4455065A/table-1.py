"""Zoom lens, 25 elements, 12.2329 to 215.2839 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 32
EPD = 0.61  # no value depends on it

POSITIONS = {  # d17, d24, d31, d48
    1: (2.0159, 171.6342, 1.5, 8.696286),
    2: (74.4159, 80.8184, 19.9158, 8.694849),
    3: (113.6159, 1.8083, 59.729, 8.673919),
}


def rows(d17, d24, d31, d48):
    """Surfaces 1 to 48: radius, thickness, index."""
    return [
        (INF, 5.5, 1.6968),  # 1
        (316.49, 26.01, None),
        (-336.67, 5.0, 1.64),
        (202.96, 0.21, None),
        (196.47, 16.34, 1.7552),  # 5
        (712.95, 1.2, None),
        (683.2, 15.1, 1.62041),
        (-320.94, 0.5, None),
        (INF, 25.0, 1.51633),
        (INF, 0.5, None),  # 10
        (1183.49, 4.5, 1.80518),
        (152.98, 20.27, 1.48749),
        (-436.16, 0.21, None),
        (208.11, 14.9, 1.48749),
        (-773.58, 0.21, None),  # 15
        (137.39, 15.79, 1.62041),
        (558.42, d17, None),
        (103.21, 2.4, 1.7725),
        (42.49, 9.88, None),
        (-3061.1, 2.2, 1.7725),  # 20
        (87.01, 12.46, None),
        (-47.16, 2.2, 1.7725),
        (502.93, 6.29, 1.92286),
        (-94.96, d24, None),
        (-778.37, 8.92, 1.48749),  # 25
        (-74.07, 0.3, None),
        (383.44, 12.44, 1.64),
        (-68.98, 2.4, 1.80518),
        (-214.43, 0.3, None),
        (78.29, 10.22, 1.48749),  # 30
        (-940.0, d31, None),
        (INF, 5.96, None),
        (-50.25, 1.4, 1.6516),
        (36.05, 4.88, 1.69895),
        (71.74, 9.57, None),  # 35
        (-43.61, 1.5, 1.64),
        (-3515.26, 8.73, 1.68893),
        (-39.93, 34.0, None),
        (147.43, 12.33, 1.48749),
        (-41.61, 2.2, 1.7552),  # 40
        (-55.38, 0.2, None),
        (255.65, 1.9, 1.7552),
        (39.47, 9.78, 1.51118),
        (-402.28, 1.1, None),
        (63.65, 5.8, 1.48749),  # 45
        (INF, 8.3, None),
        (INF, 69.2, 1.51633),
        (INF, d48, None),  # 48
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4455065A/table-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
