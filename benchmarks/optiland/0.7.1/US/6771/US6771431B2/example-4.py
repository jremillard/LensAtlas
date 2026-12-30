"""Zoom lens, 7 elements, 1 to 3.02 mm, f/2.76 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (3.05, 0.74, 0.73, 0.203201),
    2: (0.8, 2.3, 0.59, 0.216802),
    3: (0.21, 3.44, 0.49, 0.222783),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.93649, 0.163156, -0.0626538, 0.0290381, -0.00744152),
    5: (-0.116109, -0.0482655, -0.0215781, -0.0813904, 0.0142574),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (19.057, 0.29, 1.80238),  # 1
        (0.967, 0.34, None),
        (1.809, 0.38, 1.84666),
        (6.158, d4, None),
        (0.883, 0.4, 1.74013),  # 5
        (2.228, 0.11, 1.647689),
        (0.757, 0.29, None),
        (INF, 0.09, None),
        (1.966, 0.09, 1.84666),
        (1.101, 0.33, 1.603112),  # 10
        (-3.172, d11, None),
        (2.504, 0.27, 1.48749),
        (-14.081, d13, None),
        (INF, 0.37, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6771431B2/example-4")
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
