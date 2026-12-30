"""Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d12, d14
    1: (13.4631, 3.0, 3.2164),
    2: (7.5206, 3.7365, 8.4225),
    3: (2.0, 8.5914, 9.0882),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0005507, -1.8114e-06, 2.4842e-08),
    3: (0.0, 8.7085e-06, 1.9425e-06, 4.8464e-07),
    7: (0.0, -0.00057107, -1.135e-06, -1.5046e-07),
    16: (0.0, 0.0014347, -1.7252e-05, 4.0451e-07),
}  # fmt: skip


def rows(d5, d12, d14):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-11.75, 8.3, 1.5091),  # 1
        (INF, 1.22, None),
        (-5.35, 1.1, 1.7),
        (-33.69, 1.56, 1.7552),
        (-9.87, d5, None),  # 5
        (INF, 0.0, None),
        (13.26, 1.58, 1.6204),
        (-16.59, 0.1, None),
        (6.22, 2.04, 1.4875),
        (-20.99, 0.1, None),  # 10
        (18.85, 1.1, 1.7552),
        (4.41, d12, None),
        (15.61, 1.3, 1.744),
        (6.41, d14, None),
        (26.05, 2.3, 1.5182),  # 15
        (-6.28, 0.16, None),
        (INF, 1.2, 1.5163),
        (INF, 1.34, 1.5477),
        (INF, 0.3, None),
        (INF, 0.75, 1.5163),  # 20
        (INF, 1.19, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7079328B2/embodiment-4")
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
