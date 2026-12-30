"""Zoom lens, 17 elements, 30 to 107 mm, f/4.3 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d31, d37
    1: (2.22767, 10.44476, 13.9291, 0.499964),
    2: (12.97537, 5.77799, 18.20035, 0.499881),
    3: (16.95514, 0.91398, 27.53438, 0.499747),
}


def rows(d5, d12, d31, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (107.0898, 2.5, 1.51823),  # 1
        (-99.2726, 0.1, None),
        (28.8641, 1.1, 1.7847),
        (19.4065, 4.4, 1.49782),
        (623.6707, d5, None),  # 5
        (-101.683, 1.0, 1.741),
        (24.6928, 1.1, None),
        (-64.6171, 1.0, 1.741),
        (11.7906, 2.2, 1.84666),
        (114.2322, 1.2, None),  # 10
        (-18.8537, 1.0, 1.741),
        (-731.1191, d12, None),
        (INF, 1.45757, None),
        (56.9161, 1.8, 1.5168),
        (-26.1469, 3.39604, None),  # 15
        (31.5479, 3.6, 1.49782),
        (-15.149, 1.1, 1.801),
        (-67.0657, 0.1, None),
        (13.3178, 3.2, 1.51742),
        (-143.8096, 2.1, None),  # 20
        (-114.9972, 1.1, 1.84666),
        (34.8934, 2.2, 1.48749),
        (-54.4846, 2.8255, None),
        (106.3359, 2.0, 1.80518),
        (-15.0924, 0.5, 1.8044),  # 25
        (15.0522, 1.4, None),
        (INF, 1.7841, None),
        (20.5121, 2.1, 1.64769),
        (-30.0605, 1.1, None),
        (-10.0058, 1.0, 1.795),  # 30
        (-21.5527, d31, None),
        (INF, 0.5, 1.5168),
        (INF, 4.6, None),
        (INF, 1.87, 1.5168),
        (INF, 0.3, None),  # 35
        (INF, 0.7, 1.5168),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9146386B2/example-2")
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
