"""Zoom lens, 10 elements, 28.7 to 82 mm, f/3.5 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d19
    1: (30.614, 0.998, 11.53554),
    2: (13.169, 10.977, 13.32391),
    3: (1.153, 23.005, 23.92759),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -3.4707e-05, -1.536e-07, -7.7535e-10),
}  # fmt: skip


def rows(d6, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 1.804, 1.8061),  # 1
        (25.5777, 4.4414, None),
        (184.0974, 1.4158, 1.8044),
        (46.6172, 0.9004, None),
        (31.9792, 5.2236, 1.72151),  # 5
        (-3630.62, d6, None),
        (15.7299, 5.0, 1.60729),
        (-58.064, 1.5, 1.80518),
        (-168.6544, 1.0, None),
        (INF, 1.0, None),  # 10
        (19.2104, 4.8169, 1.51633),
        (-15.8262, 2.0, 1.8061),
        (19.1937, 2.563, None),
        (-232.2091, 3.7, 1.59551),
        (-17.5731, 9.0117, None),  # 15
        (-11.164, 1.0, 1.741),
        (-48.9742, d17, None),
        (-154.1875, 4.6, 1.5725),
        (-34.1504, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5262897A/example-1")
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
