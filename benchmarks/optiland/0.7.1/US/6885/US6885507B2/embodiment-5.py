"""Compact camera zoom lens with switching groups, 25-107 mm, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d12
    1: (2.7, 10.88, 8.4),
    2: (2.7, 3.78, 35.72),
    3: (0.3, 4.5, 46.71),
    4: (0.3, 2.5, 80.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 0.0001054, -2.952e-07, 3.542e-09),
    9: (0.0, 7.306e-05, -5.285e-08, 4.136e-09),
    10: (0.0, -2.337e-05, 1.064e-06, -1.619e-08),
}  # fmt: skip


def rows(d3, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-16.202, 1.8, 1.883),  # 1
        (24.23, 3.32, 1.78472),
        (-71.2, d3, None),
        (13.8, 3.9, 1.48749),
        (-13.8, 1.2, 1.84666),  # 5
        (-65.0, 0.1, None),
        (34.336, 2.78, 1.72752),
        (-20.966, d8, None),
        (-724.931, 2.66, 1.58547),
        (-20.439, 3.11, None),  # 10
        (-9.4, 1.4, 1.7725),
        (185.512, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6885507B2/embodiment-5")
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
