"""Zoom lens, 11 elements, 40.64 to 151.91 mm, f/3.5 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d22
    1: (21.98, 9.34, 14.550421),
    2: (11.71, 5.98, 32.903237),
    3: (2.16, 1.84, 91.464219),
}


def rows(d4, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-80.11, 1.5, 1.883),  # 1
        (29.54, 1.0, None),
        (30.97, 4.0, 1.75604),
        (257.0, d4, None),
        (3933.61, 2.73, 1.497),  # 5
        (-48.78, 0.16, None),
        (37.29, 3.21, 1.51742),
        (-43.14, 1.07, 1.84666),
        (-319.03, 0.16, None),
        (14.79, 3.78, 1.617),  # 10
        (58.58, 2.63, None),
        (INF, 0.72, None),
        (-166.77, 1.98, 1.834),
        (14.41, 1.25, None),
        (26.49, 2.73, 1.62045),  # 15
        (-37.73, d16, None),
        (-52.47, 3.0, 1.5927),
        (-18.1, 2.44, None),
        (-17.55, 1.2, 1.72916),
        (-61.72, 5.26, None),  # 20
        (-15.45, 1.2, 1.48749),
        (-35.11, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5319405A/photographic-lens-101")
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
