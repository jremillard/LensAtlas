"""Eyepiece of a reflex camera, 4 plastic elements, 74.9 to 90.11 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (0.77, 1.331),
    2: (1.197, 0.906),
    3: (1.601, 0.5),
}

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -3.473e-05, 7.122e-08),
    6: (0.0, 5.179e-05, -1.283e-07),
    8: (0.0, -7.236e-05, 1.616e-07),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-17.663, 2.4, 1.58547),  # 1
        (-33.693, 0.1, None),
        (120.946, 2.838, 1.58547),
        (-25.353, d4, None),
        (22.019, 3.489, 1.49176),  # 5
        (-27.01, d6, None),
        (-56.198, 1.2, 1.58547),
        (15.0, 15.0, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6141504A/table-1")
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
