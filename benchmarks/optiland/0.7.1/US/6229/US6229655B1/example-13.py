"""Zoom lens, 8 elements, 5.4 to 14 mm, f/2.34 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (16.801, 1.0, 2.012488),
    2: (7.154, 4.278, 2.022689),
    3: (1.5, 9.371, 1.975082),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00016055, 4.8397e-08, 6.7121e-08),
    12: (0.0, -0.0025048, -8.7701e-05, -1.2082e-05),
    14: (0.0, -0.00052484, 5.8442e-06, 8.7159e-09),
    17: (0.0, -0.00091828, -5.9033e-06, 2.7335e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.623, 0.65, 1.48749),  # 1
        (9.29, 1.626, None),
        (19.577, 1.4, 1.5251),
        (5.973, 2.273, None),
        (7.949, 2.008, 1.84807),  # 5
        (10.541, d6, None),
        (INF, 1.5, None),
        (5.107, 2.743, 1.64626),
        (-9.178, 0.1, None),
        (-8.533, 0.6, 1.5834),  # 10
        (7.962, 0.849, None),
        (7.572, 1.401, 1.5251),
        (8.29, d13, None),
        (9.062, 1.423, 1.5834),
        (6.924, 0.747, None),  # 15
        (11.941, 1.979, 1.5251),
        (-29.488, 0.5, None),
        (INF, 3.4, 1.54426),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6229655B1/example-13")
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
