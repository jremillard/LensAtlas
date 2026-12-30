"""Zoom lens that shares its front with the viewfinder, 28.8 to 116.3 mm, embodiment 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d21, d25
    1: (1.1108, 20.955, 3.613, 15.2963, 26.738),
    2: (10.4363, 9.3689, 1.1889, 28.7843, 26.738),
    3: (22.9108, 1.9822, 0.5695, 32.5697, 26.738),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (1.6177, -3.7456e-05, -1.5014e-07, 1.5456e-10, -1.1587e-11),
    20: (5.5402, -3.1824e-05, -1.3337e-09, -9.2158e-10, -4.7833e-12),
}  # fmt: skip


def rows(d5, d13, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (93.9459, 1.95, 1.80518),  # 1
        (46.7727, 5.5, 1.54771),
        (-187.0984, 0.1, None),
        (31.6516, 4.0, 1.48749),
        (111.827, d5, None),  # 5
        (140.3216, 1.5, 1.816),
        (13.7791, 4.2, None),
        (-31.137, 1.2, 1.741),
        (74.0456, 0.2, None),
        (26.6144, 4.0, 1.74077),  # 10
        (-23.8562, 1.05, None),
        (-19.4355, 1.1, 1.7725),
        (1861.7989, d13, None),
        (19.702, 5.616, 1.58913),
        (-24.8156, 2.127, None),  # 15
        (-20.0077, 1.2, 1.80518),
        (-85.9798, 0.3, None),
        (INF, 15.0, 1.51633),
        (INF, d19, None),
        (58.6304, 2.661, 1.48749),  # 20
        (-35.073, d21, None),
        (-32.7121, 3.0, 1.54814),
        (-17.4895, 0.774, None),
        (-18.7405, 1.499, 1.816),
        (-51.1808, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687413A/embodiment-6-photographing")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
