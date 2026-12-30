"""Zoom lens, 8 elements, 39 to 193.47 mm, f/5 to 13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d15
    1: (2.5, 5.0, 14.75, 10.11),
    2: (14.48, 2.13, 6.37, 45.6),
    3: (17.45, 1.5, 3.3, 88.61),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 4.4473e-05, -9.3328e-08, 0.0),
    12: (0.0, 1.7693e-05, -2.4582e-07, 3.4384e-09),
    13: (0.0, -4.3961e-05, -1.4116e-07, 0.0),
}  # fmt: skip


def rows(d4, d7, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-36.273, 1.5, 1.84666),  # 1
        (-66.961, 0.1, None),
        (29.3, 3.0, 1.618),
        (-156.873, d4, None),
        (-28.092, 2.6, 1.883),  # 5
        (12.945, 2.3, 1.84666),
        (80.376, d7, None),
        (17.411, 1.0, 1.84666),
        (10.438, 6.0, 1.6968),
        (-28.163, 1.11, None),  # 10
        (INF, d11, None),
        (-148.286, 2.9, 1.74077),
        (-35.297, 3.35, None),
        (-11.311, 1.5, 1.72916),
        (226.231, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6657792B2/embodiment-6")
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
