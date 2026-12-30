"""Zoom lens, 17 elements, 81.6 to 392 mm, f/4.5 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d18, d21, d26, d29
    1: (5.06, 68.13, 4.01, 33.56, 8.64, 55.107133),
    2: (33.52, 30.12, 13.56, 19.09, 9.93, 68.209463),
    3: (48.02, 2.0, 27.18, 14.38, 2.0, 80.688625),
}


def rows(d5, d13, d18, d21, d26, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (171.342, 2.5, 1.834),  # 1
        (72.5123, 10.0, 1.49782),
        (-1130.3971, 0.2, None),
        (76.7793, 9.0, 1.49782),
        (-564.6225, d5, None),  # 5
        (150.6303, 4.8, 1.78472),
        (-72.8111, 1.8, 1.8044),
        (148.0147, 4.0, None),
        (-185.3431, 1.7, 1.64),
        (35.8292, 3.5, 1.72825),  # 10
        (58.6915, 5.2, None),
        (-92.7368, 2.0, 1.795),
        (259.1229, d13, None),
        (68.1244, 5.5, 1.5168),
        (-84.3298, 0.2, None),  # 15
        (58.5569, 6.0, 1.5168),
        (-152.0505, 2.0, 1.80518),
        (182.6148, d18, None),
        (-68.4161, 2.0, 1.48749),
        (-135.8811, 2.0, None),  # 20
        (INF, d21, None),
        (130.6828, 4.0, 1.48749),
        (-102.4704, 0.1, None),
        (49.4879, 6.0, 1.48749),
        (-42.8452, 1.2, 1.834),  # 25
        (-274.1828, d26, None),
        (-886.3949, 3.7, 1.80518),
        (-27.4569, 1.1, 1.795),
        (41.0844, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8339712B2/example-2")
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
