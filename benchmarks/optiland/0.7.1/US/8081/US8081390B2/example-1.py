"""Zoom lens, 17 elements, 82.4 to 388.2 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d21, d26, d29
    1: (3.2, 23.31, 4.3, 41.57, 28.48, 42.676388),
    2: (43.54, 13.87, 13.73, 30.61, 17.65, 64.259463),
    3: (61.23, 2.1, 25.5, 34.46, 3.98, 73.573438),
}


def rows(d5, d13, d19, d21, d26, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (223.6063, 3.6, 1.80518),  # 1
        (116.8315, 9.5, 1.49782),
        (-249.2338, 0.2, None),
        (87.2218, 7.7, 1.49782),
        (455.1351, d5, None),  # 5
        (211.7845, 3.8, 1.80518),
        (65.6705, 1.8, 1.8061),
        (76.7374, 4.0, None),
        (-105.0125, 1.7, 1.64),
        (45.2343, 3.5, 1.80384),  # 10
        (223.7133, 5.2, None),
        (-58.145, 2.0, 1.795),
        (426.3599, d13, None),
        (66.9594, 5.5, 1.64),
        (-65.6978, 0.2, None),  # 15
        (66.8084, 5.2, 1.49782),
        (-65.8174, 2.0, 1.7725),
        (135.7452, 2.5, None),
        (INF, d19, None),
        (-33.5355, 2.5, 1.62041),  # 20
        (-44.0079, d21, None),
        (152.8115, 5.1, 1.48749),
        (-31.0088, 1.5, 1.80518),
        (-53.8057, 0.2, None),
        (60.487, 2.9, 1.48749),  # 25
        (-551.3152, d26, None),
        (-112.3121, 1.4, 1.795),
        (24.5333, 4.0, 1.80518),
        (80.2064, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8081390B2/example-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
