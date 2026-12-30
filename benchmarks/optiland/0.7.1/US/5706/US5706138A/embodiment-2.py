"""Zoom lens, 14 elements, 8.24 to 116.5 mm, f/1.7 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d10, d12, d30
    1: (0.92, 40.11, 4.44, 0.0),
    2: (30.26, 5.08, 10.13, 0.0),
    3: (38.86, 5.8, 0.82, 0.0),
}


def rows(d5, d10, d12, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (110.903, 2.0, 1.80518),  # 1
        (47.034, 10.8, 1.62041),
        (-348.942, 0.1, None),
        (44.732, 5.8, 1.71299),
        (146.536, d5, None),  # 5
        (77.586, 1.3, 1.804),
        (13.25, 5.7, None),
        (-17.75, 1.4, 1.6968),
        (17.75, 3.2, 1.84666),
        (-218.7, d10, None),  # 10
        (-27.17, 1.4, 1.6968),
        (-249.207, d12, None),
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),
        (INF, 2.8, None),  # 15
        (-401.207, 3.73, 1.6228),
        (-31.447, 0.1, None),
        (73.718, 4.2, 1.56384),
        (-59.425, 0.43, None),
        (41.057, 7.0, 1.48749),  # 20
        (-29.107, 1.6, 1.78472),
        (-170.68, 27.62, None),
        (44.369, 2.2, 1.51633),
        (-318.66, 0.1, None),
        (33.558, 1.2, 1.83481),  # 25
        (11.169, 1.01, None),
        (12.758, 4.0, 1.51633),
        (-27.711, 11.83, None),
        (INF, 3.5, 1.49782),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5706138A/embodiment-2")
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
