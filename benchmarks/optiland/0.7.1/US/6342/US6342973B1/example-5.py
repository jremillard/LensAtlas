"""Zoom lens, 10 elements, 1 to 24.92 mm, f/1.65 to 2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d19
    1: (0.3108, 11.0279, 2.3605, 2.3195, 0.2999381),
    2: (9.3259, 2.0129, 1.1198, 3.5403, 0.2998894),
    3: (10.4145, 0.9242, 2.7403, 1.9527, 0.2999744),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -0.0013192, -0.00025167, 3.4464e-05, -4.0494e-06),
    14: (0.0, -0.0046104, -3.4146e-05, 0.00016459, -5.2188e-05),
}  # fmt: skip


def rows(d5, d10, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (16.7047, 0.4212, 1.84666),  # 1
        (9.4054, 1.7993, 1.48749),
        (INF, 0.0818, None),
        (9.8552, 1.2186, 1.7725),
        (34.5954, d5, None),  # 5
        (13.372, 0.2454, 1.834),
        (1.832, 1.1017, None),
        (-4.4982, 0.2658, 1.54814),
        (2.4536, 0.8424, 1.84666),
        (18.5122, d10, None),  # 10
        (INF, 0.5521, None),
        (4.5868, 0.6543, 1.58313),
        (-40.8929, d13, None),
        (6.2244, 0.5234, 1.58313),
        (-16.3735, 0.6257, 1.84666),  # 15
        (2.7112, 0.9814, 1.72342),
        (-5.3161, d17, None),
        (INF, 0.9613, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6342973B1/example-5")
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
