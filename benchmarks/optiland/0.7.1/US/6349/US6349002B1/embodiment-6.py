"""Zoom lens, 8 elements, 7.2 to 13.7 mm, f/3.48 to 4.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.36  # no value depends on it

POSITIONS = {  # d3, d10, d15
    1: (15.91734, 1.0386, 4.232),
    2: (11.49608, 6.56356, 3.128),
    3: (6.99084, 11.26581, 2.931),
}

ASPHERES = {  # surface: K, A8
    10: (-0.032, -7.0794e-07),
}  # fmt: skip


def rows(d3, d10, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (263.6322, 1.8, 1.80518),  # 1
        (-68.6182, 1.0, 1.713),
        (12.4331, d3, None),
        (INF, 0.8, None),
        (6.0247, 2.5, 1.744),  # 5
        (-27.5998, 2.2, None),
        (-4.488, 0.9, 1.80518),
        (9.0355, 0.6, None),
        (-47.4915, 2.4, 1.79668),
        (-5.8028, d10, None),  # 10
        (35.244, 1.0, 1.80518),
        (24.6025, 3.2, 1.58913),
        (-13.4476, 0.5, None),
        (INF, 3.34, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6349002B1/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^2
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
