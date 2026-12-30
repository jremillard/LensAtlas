"""Zoom lens, 9 elements, 105 to 135 mm, f/2.8 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d18
    1: (5.5, 19.71, 38.393074),
    2: (11.81, 1.82, 80.795073),
}


def rows(d6, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (89.316, 3.5, 1.7859),  # 1
        (891.631, 9.2, None),
        (34.846, 4.1, 1.834),
        (92.863, 1.16, None),
        (253.905, 1.5, 1.80518),  # 5
        (30.768, d6, None),
        (INF, 5.0, None),
        (-24.463, 1.8, 1.68893),
        (-100.263, 6.62, 1.744),
        (-31.189, 0.15, None),  # 10
        (256.752, 4.3, 1.72),
        (-68.812, d12, None),
        (203.49, 3.24, 1.7552),
        (-84.468, 5.38, None),
        (-64.514, 1.5, 1.883),  # 15
        (38.903, 6.22, None),
        (40.236, 3.8, 1.51633),
        (663.651, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5734510A/embodiment-2")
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
print(json.dumps(out))
