"""Zoom lens, 14 elements, 5.1 to 14.5 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d14, d18, d24, d28
    1: (14.789, 0.124, 0.881, 0.5, 0.499448),
    2: (4.776, 0.689, 1.02, 1.886, 0.497233),
    3: (0.1, 1.51, 0.407, 3.716, 0.496619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.00019255, -1.2851e-05, 2.6328e-07, -6.077e-09, -3.6334e-10),
    28: (0.0, 1.5312e-05, -0.0014818, 6.4907e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d14, d18, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (18.854, 0.16, 1.7725),  # 1
        (5.77, 1.042, None),
        (10.89, 0.16, 1.80741),
        (10.646, 0.1, None),
        (10.738, 0.16, 1.7725),  # 5
        (7.772, 0.623, None),
        (7.776, 0.854, 1.84666),
        (14.154, d8, None),
        (6.775, 0.16, 1.834),
        (3.433, 1.228, 1.6968),  # 10
        (-9.445, 0.16, 1.75),
        (-68.305, 0.1, None),
        (4.158, 1.88, 1.618),
        (4.709, d14, None),
        (INF, 0.151, None),  # 15
        (-11.068, 0.321, 1.80518),
        (-3.57, 0.16, 1.7495),
        (5.723, d18, None),
        (6.511, 1.051, 1.671),
        (-4.877, 0.1, None),  # 20
        (6.831, 0.73, 1.67),
        (56.469, 0.406, None),
        (-3.881, 0.16, 1.7552),
        (19.942, d24, None),
        (INF, 4.0, 1.5168),  # 25
        (INF, 0.5, None),
        (INF, 2.0, 1.5168),
        (-4.0, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5963377A/example-8")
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
