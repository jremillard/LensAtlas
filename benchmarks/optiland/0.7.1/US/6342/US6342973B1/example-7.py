"""Zoom lens, 10 elements, 1 to 24.9113 mm, f/1.65 to 2.74. Optiland 0.7.1.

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
    1: (0.3162, 11.0081, 2.6712, 2.2819, 0.2999692),
    2: (9.2472, 2.0772, 1.5394, 3.4015, 0.2997673),
    3: (10.3843, 0.94, 3.1133, 1.8534, 0.2996867),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -0.0014195, -0.00023081, 4.8138e-05, -1.7041e-06),
    17: (0.0, 0.006803, -0.0026445, 0.0015822, -0.00036792),
}  # fmt: skip


def rows(d5, d10, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (19.9159, 0.4161, 1.84666),  # 1
        (10.2832, 1.8435, 1.48749),
        (-76.4666, 0.0832, None),
        (9.5273, 1.1982, 1.7725),
        (28.8296, d5, None),  # 5
        (19.2339, 0.2497, 1.834),
        (2.0061, 1.2304, None),
        (-6.3905, 0.2497, 1.5168),
        (2.4675, 0.7481, 1.84666),
        (8.2039, d10, None),  # 10
        (INF, 0.5409, None),
        (5.9779, 0.554, 1.58313),
        (-40.9226, d13, None),
        (4.7468, 0.5431, 1.7725),
        (77.5906, 0.7868, 1.84666),  # 15
        (3.3962, 1.0403, 1.58313),
        (-5.7463, d17, None),
        (INF, 0.9782, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6342973B1/example-7")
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
