"""Zoom lens, 6 elements, 29.06 to 78.74 mm, f/4.6 to 12.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11
    1: (8.5827, 8.978896),
    2: (4.0, 26.235686),
    3: (1.1, 55.829903),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (14.1468, 0.00019033, 6.9992e-06, -2.6338e-07, 1.112e-08),
    7: (-22.2132, 0.00011104, 2.1749e-06, -9.3544e-09, 1.2157e-10),
}  # fmt: skip


def rows(d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (109.9819, 1.5, 1.8061),  # 1
        (31.3706, 2.7229, None),
        (63.3271, 1.2, 1.72342),
        (12.8633, 5.4781, 1.58913),
        (-9.3805, 0.8, None),  # 5
        (INF, d6, None),
        (-44.4226, 0.25, 1.5254),
        (-66.3064, 1.8331, 1.61293),
        (-23.6902, 3.896, None),
        (-8.0849, 1.3, 1.741),  # 10
        (-38.1219, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333824B1/embodiment-6")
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
