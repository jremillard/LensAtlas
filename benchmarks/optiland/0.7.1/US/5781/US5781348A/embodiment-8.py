"""Zoom lens, 13 elements, 38.9916 to 184.2739 mm, f/3.96 to 11. Optiland 0.7.1.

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

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1456, 5.0942, 2.4786, 17.6699, 8.2242),
    2: (13.1825, 3.4256, 4.1472, 10.7902, 25.6272),
    3: (23.1413, 2.2828, 5.29, 5.7074, 48.2883),
    4: (29.6264, 1.8932, 5.6796, 1.8932, 75.6604),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.6928, -2.19013e-05, -9.86635e-09, -2.20304e-09, 2.30576e-11),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (64.8786, 4.039, 1.48749),  # 1
        (-44.0268, 1.389, 1.84666),
        (-71.2983, d3, None),
        (-47.9671, 1.01, 1.835),
        (23.321, 1.01, None),  # 5
        (18.5288, 2.903, 1.80518),
        (-82.6139, 0.694, None),
        (-22.7213, 1.01, 1.835),
        (134.9364, d9, None),
        (1262.136, 2.146, 1.5168),  # 10
        (-20.0833, d11, None),
        (INF, 2.272, None),
        (-40.8344, 1.262, 1.58518),
        (-63.1068, 0.884, None),
        (29.3204, 3.155, 1.48749),  # 15
        (-14.5314, 1.01, 1.84666),
        (-23.7048, 1.767, None),
        (-34.812, 1.641, 1.49108),
        (-26.1669, d19, None),
        (-92.0506, 3.282, 1.84666),  # 20
        (-24.0797, 0.126, None),
        (-51.8483, 1.262, 1.835),
        (527.5741, 5.049, None),
        (-14.9064, 1.515, 1.835),
        (-125.8215, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5781348A/embodiment-8")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
