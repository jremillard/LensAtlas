"""Zoom lens, 8 elements, 36 to 68.19 mm, f/4 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (26.32, 36.068592),
    2: (11.0, 44.377812),
    3: (0.3, 55.372764),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (36.6089, -6.92527e-06, 4.9e-12, 1.00873e-10, -8.08702e-13, 1.78098e-12),
    16: (-23.0781, 4.36914e-06, -7.3e-12, -5.53275e-09, 0.0, 5.45593e-13),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (102.928, 1.58, 1.72342),  # 1
        (21.673, 4.2, None),
        (77.769, 1.3, 1.7725),
        (41.343, 2.46, None),
        (28.543, 3.0, 1.80518),  # 5
        (63.422, d6, None),
        (18.847, 3.4, 1.58913),
        (289.176, 2.0, None),
        (15.849, 3.1, 1.58913),
        (30.532, 1.0, None),  # 10
        (119.937, 2.77, 1.80518),
        (13.12, 2.0, None),
        (19.607, 2.66, 1.6727),
        (127.394, 3.13, None),
        (-48.128, 1.5, 1.492),  # 15
        (-90.852, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726666A/embodiment-3")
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
