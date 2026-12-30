"""Zoom lens, 11 elements, 102.5 to 290 mm, f/4.8 to 6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d21
    1: (15.326, 21.97, 48.811926),
    2: (38.518, 14.541, 56.238641),
    3: (59.068, 1.904, 68.876799),
}


def rows(d6, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (156.5, 5.41, 1.48749),  # 1
        (-288.139, 0.15, None),
        (81.063, 1.9, 1.80518),
        (56.405, 0.15, None),
        (57.15, 6.33, 1.48749),  # 5
        (205.0, d6, None),
        (540.0, 1.4, 1.744),
        (18.14, 5.2, 1.80518),
        (57.15, 2.68, None),
        (-52.78, 1.3, 1.804),  # 10
        (149.38, d11, None),
        (INF, 0.75, None),
        (76.53, 3.73, 1.6516),
        (-76.53, 0.1, None),
        (36.45, 5.44, 1.51633),  # 15
        (-54.532, 1.3, 1.84666),
        (784.0, 42.48, None),
        (66.762, 2.5, 1.78472),
        (-334.41, 3.93, None),
        (-30.621, 1.2, 1.804),  # 20
        (-224.4, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483649B2/embodiment-1")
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
