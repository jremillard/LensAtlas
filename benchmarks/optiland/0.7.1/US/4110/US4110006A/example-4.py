"""Zoom lens, 19 elements, 150 to 600 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d19, d24, d34
    1: (1.626, 42.023, 115.327, 120.0503),
    2: (99.837, 29.719, 29.419, 120.0518),
    3: (149.645, 5.242, 4.089, 120.0509),
}


def rows(d14, d19, d24, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (344.101, 8.34, 1.48749),  # 1
        (-621.384, 0.2, None),
        (145.355, 8.16, 1.48749),
        (399.767, 27.966, None),
        (1756.358, 4.61, 1.7725),  # 5
        (237.941, 4.488, None),
        (470.798, 4.49, 1.8061),
        (181.34, 40.03, None),
        (316.069, 8.15, 1.43387),
        (-354.921, 0.15, None),  # 10
        (145.135, 7.07, 1.43387),
        (465.758, 3.0, None),
        (714.028, 3.9, 1.51633),
        (336.552, d14, None),
        (-726.82, 1.5, 1.6425),  # 15
        (60.424, 8.15, None),
        (-64.422, 1.5, 1.6425),
        (64.422, 4.05, 1.80518),
        (2507.38, d19, None),
        (531.67, 4.45, 1.60311),  # 20
        (-75.621, 2.0, None),
        (122.73, 5.3, 1.48749),
        (-78.164, 1.5, 1.834),
        (INF, d24, None),
        (158.76, 3.35, 1.48749),  # 25
        (-297.27, 0.4, None),
        (50.0, 6.5, 1.497),
        (-330.0, 2.0, 1.59551),
        (75.621, 43.2, None),
        (-256.47, 1.5, 1.53375),  # 30
        (88.509, 2.15, None),
        (181.98, 1.5, 1.79952),
        (35.701, 4.9, 1.62004),
        (-121.94, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4110006A/example-4")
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
