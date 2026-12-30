"""Zoom lens, 6 elements, 3.3 to 33 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.16  # no value depends on it

POSITIONS = {  # d3, d7, d12, d14
    1: (1.174, 6.933, 2.5, 1.870005),
    2: (8.011, 2.503, 6.93, 1.865203),
    3: (17.101, 0.501, 8.932, 1.860931),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 0.0070975, -0.0033106, 0.00090948, -9.1009e-05, 1.5581e-06),
    5: (0.0, -0.0050268, -0.0022635, -0.002049, 0.0012188, -0.00020492),
    9: (0.0, -0.0067922, 0.004376, -0.0047283, 0.0017022, -0.00028605),
    11: (0.0, 0.0089966, 0.00096879, 0.0002815, -0.00060519, 0.00027835),
    12: (0.0, 0.023388, 0.012923, -0.0090422, 0.0048878, -0.00039886),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (14.544, 0.6, 1.80741),  # 1
        (8.856, 3.2, 1.63854),
        (255.17, d3, None),
        (-11.63, 0.5, 1.7725),
        (2.135, 1.327, None),  # 5
        (5.037, 1.2, 1.7985),
        (13.642, d7, None),
        (INF, 0.4, None),
        (2.063, 1.761, 1.48749),
        (-4.393, 0.2, None),  # 10
        (-4.18, 0.655, 1.80741),
        (89.289, d12, None),
        (INF, 4.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6028717A/embodiment-10")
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
