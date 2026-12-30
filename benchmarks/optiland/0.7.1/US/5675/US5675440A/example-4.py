"""Zoom lens, 5 elements, 39.33 to 67.55 mm, f/4.65 to 7.98. Optiland 0.7.1.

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

POSITIONS = {  # d5, d9
    1: (11.049, 11.874448),
    2: (6.651, 24.398318),
    3: (3.293, 40.821208),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (19.260857, 6.07288e-05, -7.86176e-07, 4.70124e-08, -8.83415e-10),
    6: (-52.709184, 4.21345e-05, 4.06479e-07, 4.08721e-09, 5.46995e-11),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (48.8475, 2.0, 1.52542),  # 1
        (32.0461, 1.5, None),
        (79.3507, 1.45, 1.60562),
        (9.9483, 11.48, 1.51633),
        (-12.1817, d5, None),  # 5
        (-66.9274, 2.0, 1.49241),
        (-49.6773, 6.76, None),
        (-9.9388, 1.5, 1.51633),
        (-43.5202, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5675440A/example-4")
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
