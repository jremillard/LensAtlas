"""Zoom lens, 13 elements, 8.24 to 116.5 mm, f/1.7 to 2.4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d12, d28
    1: (0.93, 40.11, 4.44, 0.0),
    2: (30.26, 5.09, 10.13, 0.0),
    3: (38.85, 5.81, 0.81, 0.0),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (109.125, 2.0, 1.80518),  # 1
        (46.966, 10.8, 1.62041),
        (-400.6, 0.1, None),
        (45.57, 5.8, 1.72916),
        (152.064, d5, None),  # 5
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
        (392.892, 3.8, 1.65844),
        (-35.2, 0.1, None),
        (60.9, 4.0, 1.6228),
        (-86.0, 2.65, None),
        (37.98, 6.0, 1.51633),  # 20
        (-32.2, 1.8, 1.84666),
        (INF, 27.29, None),
        (18.878, 1.3, 1.83481),
        (10.33, 1.27, None),
        (11.78, 5.1, 1.48749),  # 25
        (-24.678, 11.72, None),
        (INF, 3.5, 1.49782),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5706138A/embodiment-3")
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
