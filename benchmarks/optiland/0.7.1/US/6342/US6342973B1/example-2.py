"""Zoom lens, 10 elements, 1 to 9.56 mm, f/1.84 to 1.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d19
    1: (0.186, 3.182, 1.241, 0.533, 1.012066),
    2: (2.334, 1.034, 0.532, 1.242, 1.019816),
    3: (3.193, 0.175, 1.162, 0.613, 1.054746),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -0.00877, -0.01005, 0.00958, -0.00464),
    14: (0.0, -0.03868, 0.01767, -0.04208, 0.02576),
    17: (0.0, -0.0003, -0.01305, 0.02785, -0.02738),
}  # fmt: skip


def rows(d5, d10, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (14.682, 0.23, 1.846663),  # 1
        (4.976, 1.29, 1.696802),
        (-25.128, 0.04, None),
        (4.163, 0.71, 1.804199),
        (10.667, d5, None),  # 5
        (6.505, 0.13, 1.834999),
        (1.304, 0.67, None),
        (-1.578, 0.13, 1.622994),
        (1.977, 0.4, 1.846663),
        (21.98, d10, None),  # 10
        (2.498, 0.37, 1.583129),
        (-14.385, 0.53, None),
        (INF, d13, None),
        (3.595, 0.27, 1.693504),
        (-10.002, 0.2, 1.846663),  # 15
        (2.856, 0.69, 1.583129),
        (-2.257, d17, None),
        (INF, 0.78, 1.516798),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6342973B1/example-2")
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
