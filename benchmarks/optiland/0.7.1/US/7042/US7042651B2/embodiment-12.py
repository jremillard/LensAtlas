"""Zoom lens, 7 elements, 4.79 to 13.06 mm, f/2.4 to 4.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.24  # no value depends on it

POSITIONS = {  # d3, d9, d11, d15
    1: (5.55, 0.51, 2.98, 0.736396),
    2: (2.79, 0.8, 5.45, 0.7333036),
    3: (0.15, 3.39, 5.49, 0.7909386),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.75008, 2.8206e-05, 1.5091e-05, -2.3234e-06),
    5: (-10.772, 0.00011765, 0.00020616, -2.1972e-05),
    7: (-0.53133, 0.0032799, -4.8597e-05, 2.9707e-05),
    9: (-1.4967, 0.015684, 0.00064902, 0.00044655),
    11: (-17.189, 0.0024182, -0.00022193, 0.0),
    13: (-57.08, -0.00132, 3.454e-05, 7.9575e-08),
}  # fmt: skip


def rows(d3, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-7.26, 0.6, 1.6779),  # 1
        (4.3, 1.04, 1.6889),
        (28.66, d3, None),
        (INF, 0.15, None),
        (12.14, 0.63, 1.497),  # 5
        (-8.12, 0.1, None),
        (3.37, 1.42, 1.7433),
        (-6.33, 0.69, 1.6889),
        (3.35, d9, None),
        (-136.31, 0.92, 1.7308),  # 10
        (9.53, d11, None),
        (10.28, 1.5, 1.8061),
        (-12.7, 1.0, None),
        (INF, 0.5, 1.5163),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042651B2/embodiment-12")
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
