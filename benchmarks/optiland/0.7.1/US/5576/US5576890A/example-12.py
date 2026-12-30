"""Zoom lens, 15 elements, 35.8 to 77.64 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d15, d21, d28
    1: (18.26, 39.45, 7.07, 13.17, 41.022938),
    2: (22.67, 13.78, 14.07, 8.09, 46.098111),
    3: (17.75, 2.44, 21.07, 3.01, 51.161933),
}


def rows(d4, d8, d15, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (791.76, 2.62, 1.80518),  # 1
        (-1937.16, 0.2, None),
        (112.86, 2.1, 1.713),
        (51.4, d4, None),
        (-317.21, 2.0, 1.7725),  # 5
        (44.52, 0.6, None),
        (43.29, 3.5, 1.84666),
        (75.72, d8, None),
        (78.89, 1.2, 1.84666),
        (31.34, 7.2, 1.55963),  # 10
        (-78204.1, 0.15, None),
        (52.3, 6.0, 1.6516),
        (-104.66, 0.15, None),
        (43.06, 3.3, 1.6516),
        (95.4, d15, None),  # 15
        (INF, 1.5, None),
        (-134.01, 3.0, 1.84666),
        (-33.45, 1.2, 1.60311),
        (102.01, 2.0, None),
        (-44.08, 1.4, 1.60311),  # 20
        (63.77, d21, None),
        (723.38, 5.3, 1.55963),
        (-26.94, 1.5, 1.80518),
        (-31.98, 0.15, None),
        (97.49, 5.0, 1.713),  # 25
        (-48.3, 2.5, None),
        (-32.1, 1.35, 1.84666),
        (-125.97, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576890A/example-12")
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
