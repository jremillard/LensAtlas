"""Zoom lens, 7 elements, 39.9 to 114 mm, f/5.57 to 12.01. Optiland 0.7.1.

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

POSITIONS = {  # d3, d9, d13
    1: (1.3, 12.5706, 11.329),
    2: (5.0302, 6.3589, 30.5499),
    3: (6.8484, 4.579, 38.671),
    4: (10.993, 1.3, 56.4039),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-2.2267, -3.5033e-05, 1.2629e-06, -8.047e-08, 2.1608e-09),
    10: (-10.0, 0.00010203, 2.2804e-07, 7.2312e-09, 1.5148e-11),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (24.6382, 2.7, 1.497),  # 1
        (-42.2, 0.8, 1.74077),
        (-97.4668, d3, None),
        (-14.9901, 0.8, 1.8042),
        (-111.282, 2.0, 1.69895),  # 5
        (-50.5754, 2.6, None),
        (INF, 1.0, None),
        (36.8153, 1.95, 1.5145),
        (-13.7793, d9, None),
        (-226.0555, 2.55, 1.58518),  # 10
        (-33.956, 3.9, None),
        (-9.4514, 1.0, 1.8042),
        (-49.3729, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6271973B1/embodiment-3")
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
