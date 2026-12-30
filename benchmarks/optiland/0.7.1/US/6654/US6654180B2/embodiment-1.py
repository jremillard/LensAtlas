"""Zoom lens, 5 elements, 9.16 to 16.9 mm, f/3.3 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (12.753, 9.856, 0.00126255),
    2: (7.081, 12.212, 0.0027299),
    3: (2.934, 15.393, 0.003801418),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.44206, 0.000107743, -6.88401e-07, 6.22159e-08, -8.90237e-10),
    6: (-1.181905, 0.000340501, -1.0488e-05, 1.33698e-06, -7.99645e-08),
    7: (-0.284026, 0.00029433, -5.32832e-06, -8.69632e-07, 5.11946e-08),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (48.9654, 1.0, 1.80348),  # 1
        (6.4201, 2.219, None),
        (8.6559, 2.002, 1.80519),
        (14.6554, d4, None),
        (INF, 0.45, None),  # 5
        (5.4696, 2.36, 1.69078),
        (-29.7518, 0.52, None),
        (10.012, 0.52, 1.84667),
        (4.2552, 3.669, None),
        (19.8824, 1.27, 1.48749),  # 10
        (-71.0785, d11, None),
        (INF, 1.39, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6654180B2/embodiment-1")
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
