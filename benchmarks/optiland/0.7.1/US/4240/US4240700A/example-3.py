"""Zoom lens, 11 elements, 36.01 to 83 mm, f/2.8 to 3.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d21
    1: (1.09, 27.284, 46.721288),
    2: (11.36, 15.404, 51.477728),
    3: (15.283, 2.365, 62.583305),
}


def rows(d5, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (12988.0, 1.6, 1.84666),  # 1
        (104.685, 4.49, 1.816),
        (-395.931, 0.16, None),
        (45.751, 5.74, 1.58913),
        (458.05, d5, None),  # 5
        (9802.181, 1.45, 1.883),
        (20.159, 8.43, None),
        (-40.152, 1.18, 1.618),
        (94.619, 0.1, None),
        (45.094, 3.68, 1.80518),  # 10
        (-108.258, d11, None),
        (-1335.144, 2.02, 1.804),
        (-73.057, 0.28, None),
        (43.537, 2.4, 1.804),
        (155.661, 0.1, None),  # 15
        (24.992, 4.31, 1.53172),
        (815.087, 0.97, None),
        (-137.003, 10.44, 1.84666),
        (21.786, 2.86, None),
        (227.782, 3.76, 1.48749),  # 20
        (-25.281, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4240700A/example-3")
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
