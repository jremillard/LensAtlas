"""Zoom lens, 7 elements, 4.50123 to 12.89931 mm, f/2.5978 to 4.5516. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (12.83567, 2.53628, 0.92173),
    2: (3.766, 6.64793, 1.78312),
    3: (1.5, 13.12278, 0.99896),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0010943, 3.8208e-05, -4.1725e-06),
    6: (0.0, -0.001547, 0.00010295, -3.2151e-06),
    9: (0.0, 0.00058224, -3.5184e-05, -1.2415e-06),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (75.8116, 0.7, 1.8061),  # 1
        (4.712, 2.0, None),
        (8.5819, 1.8, 1.84666),
        (21.0066, d4, None),
        (INF, 1.2, None),  # 5
        (116.9933, 1.8, 1.61772),
        (-3.5, 0.7, 1.7725),
        (-6.0042, 0.15, None),
        (3.5277, 1.8, 1.618),
        (7.0, 0.7, 1.84666),  # 10
        (2.661, d11, None),
        (13.8625, 1.8, 1.48749),
        (-18.5488, d13, None),
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),  # 15
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2102, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829101B2/example-11")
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
