"""Zoom lens, 10 elements, 1 to 9.73 mm, f/1.85 to 2.12. Optiland 0.7.1.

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
    1: (0.188, 3.56, 1.209, 0.777, 1.011181),
    2: (2.764, 0.984, 0.525, 1.461, 1.009906),
    3: (3.572, 0.176, 1.193, 0.793, 1.025838),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -0.01122, 0.00824, -0.01887, 0.0109),
    14: (0.0, -0.03048, 0.00647, -0.0287, 0.01968),
    17: (0.0, -0.00474, 0.02092, -0.05825, 0.04221),
}  # fmt: skip


def rows(d5, d10, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (12.559, 0.23, 1.846663),  # 1
        (4.737, 0.98, 1.696802),
        (-65.436, 0.04, None),
        (4.509, 0.62, 1.804199),
        (12.823, d5, None),  # 5
        (5.405, 0.14, 1.834999),
        (1.287, 0.69, None),
        (-1.648, 0.14, 1.622994),
        (1.991, 0.4, 1.846663),
        (INF, d10, None),  # 10
        (2.749, 0.41, 1.583129),
        (-23.471, 0.53, None),
        (INF, d13, None),
        (4.444, 0.4, 1.693504),
        (-3.063, 0.21, 1.846663),  # 15
        (8.408, 0.43, 1.583129),
        (-2.259, d17, None),
        (INF, 0.78, 1.516798),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6342973B1/example-1")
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
