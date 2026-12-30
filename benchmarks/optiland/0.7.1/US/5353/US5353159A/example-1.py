"""Zoom lens, 8 elements, 36.2 to 67.55 mm, f/4.64 to 7.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d16
    1: (3.5, 10.086, 7.0),
    2: (7.196, 6.39, 17.118),
    3: (10.086, 3.5, 30.713),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 4.2867e-05, -2.7145e-08, 4.2421e-09, -5.7314e-11),
}  # fmt: skip


def rows(d3, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (13.4535, 1.9349, 1.80518),  # 1
        (10.4525, 2.741, 1.48749),
        (21.0871, d3, None),
        (INF, 2.3438, None),
        (-8.7803, 1.058, 1.51742),  # 5
        (-15.6134, 1.7311, None),
        (252.6154, 3.2268, 1.48749),
        (-12.5422, 0.2, None),
        (84.0043, 1.9091, 1.56384),
        (-50.4845, d10, None),  # 10
        (-17.7233, 2.2, 1.6398),
        (-15.4587, 0.2, None),
        (-30.3087, 1.4124, 1.7725),
        (-478.5832, 3.5, None),
        (-22.2136, 1.716, 1.72916),  # 15
        (-102.7414, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353159A/example-1")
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
