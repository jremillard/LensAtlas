"""Zoom lens, 14 elements, 1 to 6.72 mm, f/2.45 to 3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d22, d27
    1: (0.2, 2.98, 0.4, 1.083342),
    2: (2.1, 1.35, 1.76, 1.115076),
    3: (4.48, 0.35, 3.63, 0.7049206),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-2.5135, 0.0256313, -0.0089716, 0.00353085, -0.0109185),
    11: (1.3439, 0.000855219, -0.00888809, -0.00299691, -0.00504686),
    15: (-0.468634, -0.00776638, 0.000744966, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (8.366, 0.24, 1.84666),  # 1
        (5.35, 0.72, 1.603112),
        (51.245, 0.03, None),
        (6.215, 0.43, 1.603112),
        (19.963, d5, None),  # 5
        (8.195, 0.15, 1.772499),
        (1.304, 0.62, None),
        (-8.12, 0.12, 1.712995),
        (2.792, 0.18, None),
        (4.16, 0.43, 1.84666),  # 10
        (-3.386, 0.06, None),
        (-2.239, 0.12, 1.882997),
        (-6.742, d13, None),
        (INF, 0.11, None),
        (1.445, 0.54, 1.7433),  # 15
        (-17.513, 0.54, 1.647689),
        (1.293, 0.19, None),
        (10.929, 0.11, 1.60342),
        (1.366, 0.62, 1.496999),
        (-3.616, 0.27, None),  # 20
        (2.461, 0.41, 1.43387),
        (-19.494, d22, None),
        (3.253, 0.38, 1.772499),
        (-12.739, 0.12, 1.84666),
        (28.016, 0.27, None),  # 25
        (INF, 0.32, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6931207B2/example-5")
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
