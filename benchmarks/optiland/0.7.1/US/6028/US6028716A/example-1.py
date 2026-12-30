"""Zoom lens, 9 elements, 28.84 to 101.45 mm, f/3.5 to 9. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d11, d13, d16
    1: (9.0, 1.0, 2.27, 14.06, 7.401927),
    2: (14.18, 6.08, 4.78, 4.2, 33.763897),
    3: (0.8, 8.04, 9.15, 0.95, 67.97365),
}

ASPHERES = {  # surface: K, A4, A6
    9: (5.081, 2.434e-06, 6.462e-07),
    13: (-2.521, -5.677e-05, 1.319e-07),
    14: (0.4719, 2.78e-05, 8.034e-08),
}  # fmt: skip


def rows(d4, d7, d11, d13, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-129.95, 1.3, 1.48749),  # 1
        (29.51, 1.99, None),
        (29.12, 2.2, 1.84666),
        (39.39, d4, None),
        (14.0, 1.1, 1.84666),  # 5
        (11.92, 3.0, 1.48749),
        (-234.68, d7, None),
        (INF, 2.5, None),
        (-19.7, 1.5, 1.6932),
        (-21.42, 2.0, 1.84666),  # 10
        (-62.22, d11, None),
        (25202.75, 4.1, 1.7725),
        (-15.62, d13, None),
        (-18.26, 1.5, 1.6968),
        (73.66, 2.3, 1.84666),  # 15
        (218.48, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6028716A/example-1")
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
