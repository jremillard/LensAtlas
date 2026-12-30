"""Zoom lens, 7 elements, 3.75003 to 11.1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (11.85, 1.12, 0.8910243),
    2: (2.69, 9.04, 0.8949273),
    3: (1.1, 13.12, 0.8929535),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-1.52122, 0.00211152, -1.34125e-05),
    11: (64.9763, 0.000359566, -5.3652e-05),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (60.17, 1.0, 1.7433),  # 1
        (3.472, 2.78, None),
        (8.363, 4.13, 1.84666),
        (17.062, d4, None),
        (INF, 1.1, None),  # 5
        (6.211, 4.78, 1.6968),
        (-10.395, 0.31, None),
        (-6.817, 2.0, 1.84666),
        (-2163.195, 1.2, None),
        (10.043, 1.6, 1.73077),  # 10
        (21.256, d11, None),
        (154.453, 1.0, 1.804),
        (-23.948, 3.1, None),
        (INF, 3.1, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6208472B1/example-2")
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
