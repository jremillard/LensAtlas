"""Zoom lens, 16 elements, 36.2 to 103 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d29
    1: (0.98, 12.52, 10.04, 52.36),
    2: (10.62, 6.77, 6.16, 65.3),
    3: (19.77, 1.49, 2.28, 78.24),
}


def rows(d6, d14, d20, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (150.69, 1.3, 1.805),  # 1
        (58.13, 0.4, None),
        (66.23, 6.2, 1.603),
        (-128.09, 0.1, None),
        (33.14, 3.9, 1.603),  # 5
        (67.54, d6, None),
        (62.79, 1.0, 1.796),
        (17.07, 3.0, None),
        (-213.87, 3.5, 1.805),
        (-20.49, 1.0, 1.796),  # 10
        (-194.15, 2.7, None),
        (-21.48, 1.0, 1.713),
        (17.23, 3.5, 1.796),
        (-696.58, d14, None),
        (122.05, 4.0, 1.713),  # 15
        (-24.8, 0.4, None),
        (-21.54, 1.0, 1.805),
        (-38.91, 0.1, None),
        (35.07, 2.0, 1.568),
        (72.08, d20, None),  # 20
        (INF, 0.8, None),
        (21.96, 4.0, 1.563),
        (34.58, 1.5, 1.796),
        (20.5, 2.0, None),
        (104.25, 4.0, 1.518),  # 25
        (-31.38, 0.1, None),
        (-95.95, 5.5, 1.563),
        (-16.37, 1.4, 1.796),
        (-45.88, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4632519A/table-4")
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
