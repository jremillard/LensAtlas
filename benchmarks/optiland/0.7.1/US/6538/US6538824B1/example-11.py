"""Zoom lens, 8 elements, 5.0999 to 14.70617 mm, f/2.5214 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d14, d16, d21
    1: (13.84782, 1.91123, 1.8912, 0.372076),
    2: (5.58395, 8.49778, 1.0, 0.341359),
    3: (1.9, 13.77965, 1.0, 0.338607),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.00040241, -2.3596e-05, -1.8718e-06),
    13: (0.0, -0.00064358, 5.1034e-06, 5.9906e-06),
}  # fmt: skip


def rows(d8, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (55.0608, 1.48, 1.84666),  # 1
        (-210.3988, 0.15, None),
        (58.5014, 0.7, 1.8061),
        (6.9103, 2.1504, None),
        (-3974000.0, 0.7, 1.7725),  # 5
        (22.4439, 0.15, None),
        (9.2836, 1.68, 1.84666),
        (17.7842, d8, None),
        (INF, 0.8, None),
        (4.2409, 2.9, 1.8061),  # 10
        (-15240000.0, 0.7, 1.84666),
        (3.1782, 0.8605, None),
        (6.0183, 1.66, 1.8061),
        (34.6909, d14, None),
        (34.2725, 1.93, 1.72916),  # 15
        (-15.9762, d16, None),
        (INF, 1.01, 1.51633),
        (INF, 1.44, 1.54771),
        (INF, 0.8, None),
        (INF, 0.8, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6538824B1/example-11")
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
